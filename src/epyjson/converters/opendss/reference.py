"""Freezes an OpenDSS circuit into a plain power flow, and writes it as matching OpenDSS and e-JSON files (see
README.md)."""

import os
import re
import shutil

import numpy as np

from ...dumper import dump_pretty
from ._util import (
    _PHASES, _c2a, _node_voltages, _bus_names, _in_service, _yprim, _ground_shunts, _iterate, _cmd,
)
from .convert import from_opendss


# Equivalent ZIP fractions [Z_p, I_p, P_p, Z_q, I_q, P_q] for each load model's in band behaviour.
_ZIP_FRACTIONS = {
    1: [0, 0, 1, 0, 0, 1], 2: [1, 0, 0, 1, 0, 0], 3: [0, 0, 1, 1, 0, 0], 5: [0, 1, 0, 0, 1, 0], 6: [0, 0, 1, 0, 0, 1],
    7: [0, 0, 1, 1, 0, 0],
}


# Control classes, which are disabled in a frozen circuit.
_CONTROL_CLASSES = {"regcontrol", "capcontrol", "swtcontrol", "invcontrol", "expcontrol", "storagecontroller"}


# Load settings that make OpenDSS's ZIP model apply at all voltages.
_NO_BAND = "vminpu=0 vmaxpu=10 vlowpu=0"


def freeze_opendss_circuit(tolerance=1e-10):
    """Modifies the circuit loaded in OpenDSSDirect.py so that it's a plain power flow, which e-JSON represents exactly.

    The circuit is solved, and then:

    - transformer taps and capacitor states are set explicitly to their solved values, control elements are disabled
      (and the control mode is off), so there are no control loops outside the power flow, and fully open elements
      are disabled;
    - each load becomes a ZIP load (model 8) with the ZIP fractions of its model's in band behaviour, and the voltage
      band disabled, so that it's a ZIP load at all voltages; the load multiplier is baked into kW and kvar;
    - Vsource angles are set to 0, since e-JSON infeeders have no angle;
    - load shapes, which aren't used in a snapshot power flow, are reduced to a single point;
    - transformers' anti-float shunts (ppm_antifloat) are replaced by explicit constant impedance loads,
      `<transformer>__ppm_<winding>_<node>`, with the same admittances.

    The circuit is re-solved, and a list of the changes is returned. Loads outside the voltage band at the original
    solution now behave differently, so the solution changes.
    """
    import opendssdirect as dss

    changes = []
    _cmd(dss, f"set tolerance={tolerance} maxiterations=100")
    dss.Solution.Solve()
    if not dss.Solution.Converged():
        raise RuntimeError("the OpenDSS solution hasn't converged")

    for _ in _iterate(dss.Transformers):
        name = dss.Transformers.Name()
        taps = []
        for w in range(1, dss.Transformers.NumWindings() + 1):
            dss.Transformers.Wdg(w)
            taps.append(dss.Transformers.Tap())
        _cmd(dss, f"edit transformer.{name} taps=[{' '.join(repr(t) for t in taps)}]")
        if any(t != 1 for t in taps):
            changes.append(f"transformer.{name}: taps fixed at {taps}")
    for _ in _iterate(dss.Capacitors):
        states = dss.Capacitors.States()
        _cmd(dss, f"edit capacitor.{dss.Capacitors.Name()} states=[{' '.join(map(str, states))}]")
        if not all(states):
            changes.append(f"capacitor.{dss.Capacitors.Name()}: step states fixed at {states}")
    for elem in dss.Circuit.AllElementNames():
        if elem.split(".")[0].lower() in _CONTROL_CLASSES:
            dss.Circuit.SetActiveElement(elem)
            if dss.CktElement.Enabled():
                _cmd(dss, f"{elem}.enabled=no")
                changes.append(f"{elem.lower()}: disabled")
    _cmd(dss, "set controlmode=off")

    # Open terminals aren't saved by "save circuit", and e-JSON can only represent elements that are entirely in or out
    # of service, so fully open elements are disabled.
    for elem in dss.Circuit.AllElementNames():
        dss.Circuit.SetActiveElement(elem)
        if not dss.CktElement.Enabled():
            continue
        n_terms, n_conds = dss.CktElement.NumTerminals(), dss.CktElement.NumConductors()
        open_conds = [(t, c) for t in range(1, n_terms + 1) for c in range(1, n_conds + 1)
                      if dss.CktElement.IsOpen(t, c)]
        if open_conds and _in_service(dss):
            raise ValueError(f"{elem} is partly open (terminal, conductor: {open_conds}), which can't be represented")
        if open_conds:
            _cmd(dss, f"{elem}.enabled=no")
            changes.append(f"{elem.lower()}: open, so disabled (any shunt admittance at its closed end is removed)")

    # Load shapes aren't used in a snapshot power flow, but "save circuit" writes all their data.
    for shape in dss.LoadShape.AllNames():
        if shape.lower() != "default":
            _cmd(dss, f"edit loadshape.{shape} npts=1 interval=1 mult=[1]")
    changes.append("load shapes reduced to a single point, since they aren't used in a snapshot power flow")

    for _ in _iterate(dss.Vsources):
        if dss.Vsources.AngleDeg() != 0:
            changes.append(f"vsource.{dss.Vsources.Name()}: angle {dss.Vsources.AngleDeg()} set to 0")
            dss.Vsources.AngleDeg(0)

    load_mult = dss.Solution.LoadMult()
    for _ in _iterate(dss.Loads):
        name, model = dss.Loads.Name(), dss.Loads.Model()
        if model == 4:
            cvr = (dss.Loads.CVRwatts(), dss.Loads.CVRvars())
            if all(e in (0, 1, 2) for e in cvr):
                zipv = [float(cvr[0] == 2), float(cvr[0] == 1), float(cvr[0] == 0),
                        float(cvr[1] == 2), float(cvr[1] == 1), float(cvr[1] == 0)]
            else:
                zipv = _ZIP_FRACTIONS[1]
                changes.append(f"load.{name}: CVR exponents {cvr} can't be represented; constant power used")
        elif model == 8:
            zipv = dss.Loads.ZipV()[:6]
        else:
            zipv = _ZIP_FRACTIONS.get(model, _ZIP_FRACTIONS[1])
        kw, kvar = dss.Loads.kW() * load_mult, dss.Loads.kvar() * load_mult
        _cmd(dss, f"edit load.{name} kW={kw!r} kvar={kvar!r} model=8 zipv=[{' '.join(map(repr, zipv))} 0] {_NO_BAND}")
        changes.append(f"load.{name}: model {model} replaced by ZIP {zipv}, with no voltage band")
    if load_mult != 1:
        _cmd(dss, "set loadmult=1")
        changes.append(f"load multiplier {load_mult} baked into the loads")

    # Each transformer's anti-float shunts are the row sums of its YPrim (see _transformers).
    for _ in _iterate(dss.Transformers):
        name = dss.Transformers.Name()
        dss.Circuit.SetActiveElement(f"transformer.{name}")
        y_ground = _ground_shunts(_yprim(dss))
        if not np.any(y_ground):
            continue
        p, buses, order = dss.CktElement.NumPhases(), _bus_names(dss), dss.CktElement.NodeOrder()
        shunts = [(w, buses[w], order[k], y_ground[k]) for w in range(len(buses)) for k in
                  range(w * (p + 1), (w + 1) * (p + 1)) if order[k] != 0 and y_ground[k] != 0]
        _cmd(dss, f"edit transformer.{name} ppm_antifloat=0")
        for w, bus, node, y in shunts:
            dss.Circuit.SetActiveBus(bus)
            kv = dss.Bus.kVBase() or 1.0
            s = complex((kv * 1e3) ** 2 * y.conjugate() / 1e3)
            _cmd(dss, f"new load.{name}__ppm_{w + 1}_{node} phases=1 bus1={bus}.{node} conn=wye kV={kv!r} "
                      f"kW={s.real!r} kvar={s.imag!r} model=8 zipv=[1 0 0 1 0 0 0] {_NO_BAND}")
        changes.append(f"transformer.{name}: anti-float shunts replaced by loads {name}__ppm_*")

    dss.Solution.Solve()
    if not dss.Solution.Converged():
        raise RuntimeError("the frozen OpenDSS circuit's solution hasn't converged")
    return changes


# Classes with built-in objects, which "save circuit" writes even though they're unchanged.
_BUILTIN_CLASSES = ("GrowthShape", "Spectrum", "TCC_Curve", "LoadShape")


def _builtin_objects(dss):
    """Returns the names ("class.name", lower case) of OpenDSS's built-in objects in _BUILTIN_CLASSES.

    Clears OpenDSS's circuit."""
    _cmd(dss, "clear")
    _cmd(dss, "new circuit.builtins")
    names = set()
    for cls in _BUILTIN_CLASSES:
        dss.Circuit.SetActiveClass(cls)
        names |= {f"{cls}.{n}".lower() for n in dss.ActiveClass.AllNames()}
    _cmd(dss, "clear")
    return names


def _write_single_master(dss_dir, builtins, buses):
    """Replaces the files written by "save circuit" in dss_dir by a single Master.dss, without anything that isn't
    needed for a power flow.

    Redirected files are inlined, except for energy meters and monitors (if there are energy meters, "save circuit"
    writes the elements in each meter's zone to files in a subdirectory, which are inlined); objects that just
    re-declare OpenDSS's built-in objects are dropped; and bus coordinates are
    inlined as SetBusXY commands, for the circuit's buses (BusCoords ignores others, but SetBusXY doesn't). The
    "Last saved by" comment is dropped, so that the file only changes if the circuit does.
    """
    def is_builtin(line):
        m = re.match(r'\s*new\s+"?([^"\s]+)"?', line, re.IGNORECASE)
        return m is not None and m.group(1).lower() in builtins

    out = []
    with open(os.path.join(dss_dir, "Master.dss")) as f:
        master = f.read().splitlines()
    for line in master:
        words = line.split()
        command = words[0].lower() if words else ""
        if command == "redirect":
            name = words[1]
            if name.lower() in ("energymeter.dss", "monitor.dss"):
                continue
            with open(os.path.join(dss_dir, name)) as f:
                lines = [x for x in f.read().splitlines() if x.strip() and not is_builtin(x)]
            if lines:
                out += [f"! {name}"] + lines
        elif command == "buscoords":
            with open(os.path.join(dss_dir, words[1])) as f:
                coords = [[x.strip() for x in row.split(",")] for row in f.read().splitlines() if row.strip()]
            out += [f"SetBusXY bus={bus} x={x} y={y}" for bus, x, y, *_ in coords if bus.lower() in buses]
        elif not line.startswith("! Last saved by"):  # Its timestamp would change the file every time.
            out.append(line)
    shutil.rmtree(dss_dir)
    os.makedirs(dss_dir)
    with open(os.path.join(dss_dir, "Master.dss"), "w") as f:
        f.write("\n".join(out) + "\n")


def write_reference(dss_path, out_dir, tolerance=1e-10, check_tol_pu=1e-8, source=None):
    """Writes a frozen version of an OpenDSS circuit (see freeze_opendss_circuit) as OpenDSS and e-JSON files.

    The OpenDSS circuit at dss_path is frozen and saved, with OpenDSS's "save circuit", and made into a single file,
    `<out_dir>/dss/Master.dss`, with explicit bus voltage bases, and without anything that isn't needed for a power flow
    (see _write_single_master). The saved circuit is then compiled and solved from cold, checked against the frozen
    circuit's solution (to within check_tol_pu), and converted to `<out_dir>/<name>.json`, where name is out_dir's last
    component. The e-JSON's user_data records the changes from the original circuit, under "opendss_reference", with
    source (by default dss_path's file name) identifying the original circuit. OpenDSS's solution of the saved circuit
    is written to `<out_dir>/<name>.opendss.json`: bus voltages, line to ground in V, by bus, with each bus's phases and
    v_base, as for e-JSON nodes. Returns the e-JSON dict.
    """
    import opendssdirect as dss

    dss.Basic.AllowEditor(False)
    builtins = _builtin_objects(dss)
    _cmd(dss, f'compile "{os.path.abspath(dss_path)}"')
    changes = freeze_opendss_circuit(tolerance)
    v_frozen = _node_voltages(dss)
    v_bases = {}
    for bus in dss.Circuit.AllBusNames():
        dss.Circuit.SetActiveBus(bus)
        v_bases[bus] = dss.Bus.kVBase()

    dss_dir = os.path.abspath(os.path.join(out_dir, "dss"))
    shutil.rmtree(dss_dir, ignore_errors=True)
    os.makedirs(out_dir, exist_ok=True)  # OpenDSS creates dss_dir, but not its parents.
    _cmd(dss, f'save circuit dir="{dss_dir}"')
    # "save circuit" doesn't make the bus voltage bases explicit: it relies on CalcVoltageBases, which it comments out.
    with open(os.path.join(dss_dir, "BusVoltageBases.dss"), "a") as f:
        for bus, kv in v_bases.items():
            if kv > 0:
                f.write(f"SetkVBase bus={bus} kVLN={kv!r}\n")
    _write_single_master(dss_dir, builtins, set(v_bases))

    _cmd(dss, f'compile "{os.path.join(dss_dir, "Master.dss")}"')
    try:
        dss.Circuit.AllBusVolts()
        raise RuntimeError("the saved circuit has a solution before it's solved")
    except Exception as e:
        if "not initialized" not in str(e):
            raise
    _cmd(dss, f"set tolerance={tolerance} maxiterations=100")
    dss.Solution.Solve()
    if not dss.Solution.Converged():
        raise RuntimeError("the saved circuit's solution hasn't converged")
    v_saved = _node_voltages(dss)
    for bus in dss.Circuit.AllBusNames():
        dss.Circuit.SetActiveBus(bus)
        if abs(dss.Bus.kVBase() - v_bases[bus]) > 1e-12 * max(v_bases[bus], 1):
            raise RuntimeError(f"bus {bus}'s voltage base wasn't saved correctly")
    dv = max(abs(v_saved[k] - v) / ((v_bases[k[0]] or 1) * 1e3) for k, v in v_frozen.items())
    if set(v_saved) != set(v_frozen) or dv > check_tol_pu:
        raise RuntimeError(f"the saved circuit's solution differs from the frozen circuit's (max |dV| {dv:.2e} pu)")

    # OpenDSS's solution, by bus: like e-JSON nodes, with v_base and voltages line to ground, in V.
    buses = {}
    for bus in dss.Circuit.AllBusNames():
        dss.Circuit.SetActiveBus(bus)
        nodes = sorted(n for n in dss.Bus.Nodes() if n in _PHASES)
        buses[bus] = {
            "phs": [_PHASES[n] for n in nodes], "v_base": dss.Bus.kVBase() * 1e3,
            "v": [_c2a(v_saved[(bus, n)]) for n in nodes],
        }
    solution = {
        "description": "OpenDSS's solution of dss/Master.dss, solved from cold: bus voltages line to ground, in V.",
        "opendss_version": dss.Basic.Version().splitlines()[0],
        "tolerance": tolerance,
        "converged": dss.Solution.Converged(),
        "iterations": dss.Solution.Iterations(),
        "buses": buses,
    }

    ejson = from_opendss()
    if any("v" in c for c in ejson["components"] if c["type"] == "Node"):
        raise RuntimeError("the e-JSON has node voltages, which would give a warm start")
    ejson["user_data"]["opendss_reference"] = {
        "source": source or os.path.basename(dss_path),
        "description": "Frozen version of the OpenDSS circuit, for comparing solvers: see freeze_opendss_circuit in "
                       "epyjson.converters.opendss. The dss directory has the OpenDSS version.",
        "changes": changes,
        "opendss_iterations": dss.Solution.Iterations(),
    }
    name = os.path.basename(os.path.normpath(out_dir))
    with open(os.path.join(out_dir, f"{name}.json"), "w") as f:
        dump_pretty(ejson, f, float_precision=None)  # Full precision, so that the e-JSON matches the OpenDSS script.
    with open(os.path.join(out_dir, f"{name}.opendss.json"), "w") as f:
        dump_pretty(solution, f, float_precision=None)
    return ejson
