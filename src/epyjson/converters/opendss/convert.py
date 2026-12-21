"""Converts an OpenDSS circuit, at its solution, to e-JSON (see README.md)."""

import math
import warnings

import numpy as np

from ._util import (
    _PHASES, _c2a, _node_voltages, _v, _phase, _bus_names, _con, _in_service, _yprim, _ground_shunts, _iterate,
    _property, _cmd,
)


# How the conversion represents OpenDSS circuits, recorded in the e-JSON's user_data.
_METHOD = [
    "The e-JSON is a snapshot of the OpenDSS solution, with OpenDSS's control and voltage dependent behaviour frozen.",
    "Voltages are line to ground (voltage_type lg), and each node's v_base is the OpenDSS bus's kVBase.",
    "OpenDSS bus nodes 1, 2, 3 and 4 are phases A, B, C and N, and node 0 (ground) is G. Wye star points are explicit, "
    "on G or N.",
    "Each Vsource is an ideal infeeder, grounded, on an internal node <bus>__<vsource>, connected to its bus by a line "
    "<vsource>__z with the Vsource's internal impedance. The Vsource's angle isn't represented.",
    "Lines (including switches) are pi models from OpenDSS's primitive admittance matrices (YPrim), with length 1 and "
    "matrices in Ohms and S. Lines with all the conductors at a terminal open are out of service.",
    "Transformer taps at the solution are baked into nom_turns_ratio. Each winding's resistance is on its own side, "
    "and the leakage reactance is split equally between the sides, using the tapped winding voltages as bases.",
    "OpenDSS's transformer anti-float shunts to ground (ppm_antifloat) are constant admittance wye loads to G, "
    "<transformer>__ppm_<winding>.",
    "Capacitors are constant admittance loads, with their step states at the solution applied.",
    "Load phases whose voltage at the solution is outside (Vminpu, Vmaxpu] are represented by the combination of "
    "constant current and constant admittance that OpenDSS uses there.",
    "Single phase loads, capacitors and transformer windings are only delta wired between two live terminals: OpenDSS "
    "conn=delta with a grounded terminal becomes wye to G, and conn=wye between two phases becomes delta.",
]


class _Notes:
    """Collects adjustments and warnings for particular elements; warnings are also issued as Python warnings."""

    def __init__(self):
        self.adjustments, self.warnings = [], []

    def adjust(self, element, note):
        self.adjustments.append({"element": element, "note": note})

    def warn(self, element, note):
        warnings.warn(f"{element}: {note}")
        self.warnings.append({"element": element, "note": note})


# Classes that aren't circuit elements in the e-JSON sense, and can be ignored.
_IGNORED_CLASSES = {"regcontrol", "capcontrol", "energymeter", "monitor", "swtcontrol", "fuse", "recloser", "relay"}


def from_dss_file(path, solve=True):
    """Compiles (and by default solves) the OpenDSS file at path, and returns the circuit as an e-JSON dict."""
    import opendssdirect as dss

    dss.Basic.AllowEditor(False)  # Otherwise, "show" commands in the file try to start an editor.
    _cmd(dss, f'compile "{path}"')
    if solve:
        dss.Solution.Solve()
    return from_opendss()


def from_opendss():
    """Returns the solved circuit currently loaded in OpenDSSDirect.py as an e-JSON dict."""
    import opendssdirect as dss

    notes = _Notes()
    if not dss.Solution.Converged():
        notes.warn("circuit", "the OpenDSS solution hasn't converged, so frozen settings may not be meaningful")

    node_vs = _node_voltages(dss)
    comps = _nodes(dss, node_vs, notes)
    comps += _vsources(dss, notes)
    comps += _lines(dss, notes)
    comps += _transformers(dss, notes)
    comps += _loads(dss, node_vs, notes)
    comps += _capacitors(dss, notes)

    grounded = {con["node"] for c in comps for con in c.get("cons", []) if "G" in con["phs"]}
    for c in comps:
        if c["type"] == "Node" and c["id"] in grounded:
            c["phs"].append("G")

    handled = {"vsource", "line", "transformer", "load", "capacitor"}
    for name in dss.Circuit.AllElementNames():
        cls = name.split(".")[0].lower()
        if cls not in handled and cls not in _IGNORED_CLASSES:
            dss.Circuit.SetActiveElement(name)
            if dss.CktElement.Enabled():
                notes.warn(name.lower(), "unsupported element type; skipped")

    conversion = {
        "converter": "epyjson.converters.opendss",
        "method": _METHOD,
        "opendss_solution": {
            "converged": dss.Solution.Converged(), "tolerance": dss.Solution.Convergence(),
            "iterations": dss.Solution.Iterations(), "load_mult": dss.Solution.LoadMult(),
        },
        "adjustments": notes.adjustments,
        "warnings": notes.warnings,
    }
    return {
        "ejson_version": "2.0.0", "id": dss.Circuit.Name(), "voltage_type": "lg",
        "user_data": {"opendss_conversion": conversion}, "components": comps,
    }


def _nodes(dss, node_vs, notes):
    comps = []
    for bus in dss.Circuit.AllBusNames():
        dss.Circuit.SetActiveBus(bus)
        nodes = sorted(n for n in dss.Bus.Nodes() if n in _PHASES)
        skipped = [n for n in dss.Bus.Nodes() if n not in _PHASES]
        if skipped:
            notes.warn(bus, f"nodes {skipped} can't be mapped to e-JSON phases; skipped")
        v_base = dss.Bus.kVBase() * 1e3
        if v_base <= 0:
            v_base = max(abs(node_vs[(bus, n)]) for n in nodes) or 1.0
            notes.warn(bus, f"no voltage base; using {v_base:.6g} V from the solution")
        comp = {"id": bus, "type": "Node", "phs": [_PHASES[n] for n in nodes], "v_base": v_base}
        if dss.Bus.Coorddefined():
            comp["xy"] = [dss.Bus.X(), dss.Bus.Y()]
        comps.append(comp)
    return comps


def _vsources(dss, notes):
    """Each Vsource is an infeeder on an internal node, connected to its bus by a line with its internal impedance."""
    comps = []
    for _ in _iterate(dss.Vsources):
        name = dss.CktElement.Name().lower()
        n = dss.CktElement.NumPhases()
        bus = _bus_names(dss)[0]
        nodes = dss.CktElement.NodeOrder()[:n]
        if dss.Vsources.AngleDeg() != 0:
            notes.warn(name, f"its angle of {dss.Vsources.AngleDeg()} degrees isn't represented")
        v_ln = dss.Vsources.BasekV() * 1e3 * dss.Vsources.PU() / (math.sqrt(3) if n > 1 else 1)
        dss.Circuit.SetActiveBus(bus)
        internal = f"{bus}__{name}"
        z = np.linalg.inv(_yprim(dss)[:n, :n])
        comps += [
            {"id": internal, "type": "Node", "phs": [_phase(x, name) for x in nodes],
             "v_base": dss.Bus.kVBase() * 1e3 or v_ln},
            {"id": name, "type": "Infeeder", "cons": [_con(internal, list(nodes) + [0], name)], "v_setpoint": v_ln},
            {"id": f"{name}__z", "type": "Line", "cons": [_con(internal, nodes, name), _con(bus, nodes, name)],
             "length": 1.0, "z_matrix": [[_c2a(x) for x in row] for row in z]},
        ]
    return comps


def _lines(dss, notes):
    """Lines (and switches) as pi models, from OpenDSS's primitive admittance matrices: length 1, in Ohms and S."""
    comps = []
    for _ in _iterate(dss.Lines):
        if not dss.CktElement.Enabled():
            continue
        name = dss.CktElement.Name().lower()
        n = dss.CktElement.NumConductors()
        buses = _bus_names(dss)
        order = dss.CktElement.NodeOrder()
        in_service = _in_service(dss)
        open_conds = [(t, c) for t in (1, 2) for c in range(1, n + 1) if dss.CktElement.IsOpen(t, c)]
        if open_conds and in_service:
            notes.warn(name, f"conductors {open_conds} (terminal, conductor) are open, which isn't supported; treated "
                             "as closed")
        elif open_conds:
            notes.adjust(name, "open, so out of service")
        # An open line's YPrim is (almost) zero, so get its impedance with it closed, then restore it. Rebuilding the Y
        # matrix updates YPrim.
        if open_conds:
            for t in (1, 2):
                dss.CktElement.Close(t, 0)
            dss.Solution.BuildYMatrix(1, 1)
            dss.Circuit.SetActiveElement(name)
        y = _yprim(dss)
        if open_conds:
            for t, c in open_conds:
                dss.CktElement.Open(t, c)
            dss.Solution.BuildYMatrix(1, 1)
            dss.Circuit.SetActiveElement(name)
        y_series = -y[:n, n:]
        y_shunt = 2 * (y[:n, :n] - y_series)
        comp = {
            "id": name, "type": "Line",
            "cons": [_con(buses[0], order[:n], name), _con(buses[1], order[n:], name)],
            "length": 1.0,
            "z_matrix": [[_c2a(x) for x in row] for row in np.linalg.inv(y_series)],
            "in_service": in_service,
        }
        if np.abs(y_shunt).max() > 0:
            comp["y_shunt_matrix"] = [[_c2a(x) for x in row] for row in y_shunt]
        comps.append(comp)
    return comps


def _transformers(dss, notes):
    comps = []
    for _ in _iterate(dss.Transformers):
        if not dss.CktElement.Enabled():
            continue
        name = dss.CktElement.Name().lower()
        if dss.Transformers.NumWindings() != 2:
            notes.warn(name, "only two-winding transformers are supported; skipped")
            continue
        for prop in ["%imag", "%noloadloss"]:
            if float(_property(dss, name, prop)) != 0:
                notes.warn(name, f"{prop} (magnetising branch) isn't supported; ignored")

        p = dss.CktElement.NumPhases()
        buses = _bus_names(dss)
        order = dss.CktElement.NodeOrder()
        windings = []
        for w in (1, 2):
            dss.Transformers.Wdg(w)
            nodes = order[(w - 1) * (p + 1):w * (p + 1)]
            is_delta = dss.Transformers.IsDelta()
            if is_delta and p == 1 and 0 in nodes[:2]:
                # A single phase "delta" winding with a grounded terminal is a wye winding.
                is_delta, nodes = False, [nodes[0] + nodes[1], 0]
                notes.adjust(name, f"winding {w} is conn=delta with a grounded terminal, so it's wye")
            elif not is_delta and p == 1 and nodes[1] in (1, 2, 3):
                is_delta = True
                notes.adjust(name, f"winding {w} is conn=wye between two phases, so it's delta")
            kv, kva, tap = dss.Transformers.kV(), dss.Transformers.kVA(), dss.Transformers.Tap()
            # Winding voltage: kV is line to line for multi-phase transformers, and the winding voltage otherwise.
            v_wdg = kv * 1e3 / (math.sqrt(3) if p > 1 and not is_delta else 1.0) * tap
            if is_delta:
                wdg_nodes = nodes[:2] if p == 1 else nodes[:p]
            else:
                wdg_nodes = list(nodes[:p]) + [_star(nodes[p], name)]
            if tap != 1:
                notes.adjust(name, f"winding {w} tap of {tap} baked into nom_turns_ratio")
            windings.append({
                "bus": buses[w - 1], "nodes": wdg_nodes, "is_delta": is_delta, "kv": kv, "kva": kva,
                "v_wdg": v_wdg, "z_base": v_wdg ** 2 / (kva * 1e3 / p), "r_pct": dss.Transformers.R(),
            })
        w1, w2 = windings
        r = w1["v_wdg"] / w2["v_wdg"]
        # The leakage reactance, on winding 1's base, is split equally between the windings.
        x = dss.Transformers.Xhl() / 100 * w1["z_base"]
        z_p = w1["r_pct"] / 100 * w1["z_base"] + 0.5j * x
        z_s = w2["r_pct"] / 100 * w2["z_base"] + 0.5j * x / r ** 2

        letters = ["d" if w["is_delta"] else "yn" for w in windings]
        if p == 1:
            clock = {(False, False): 0, (True, True): 0, (True, False): 11, (False, True): 1}[
                (w1["is_delta"], w2["is_delta"])]
        elif w1["is_delta"] == w2["is_delta"]:
            clock = 0
        else:
            # ANSI (lag): the high voltage side leads by 30 degrees; lead: it lags.
            clock = 1 if _property(dss, name, "LeadLag").lower().startswith("lag") else 11

        # OpenDSS adds a small shunt to ground at each terminal conductor (ppm_antifloat), which matters for otherwise
        # floating windings. It's the only shunt to ground in the transformer, so it's the row sum of YPrim.
        y_ground = _ground_shunts(_yprim(dss))
        for w, wdg in enumerate(windings):
            ph = [(n, y_ground[w * (p + 1) + k]) for k, n in enumerate(order[w * (p + 1):(w + 1) * (p + 1)])]
            ph = [(n, y) for n, y in ph if n != 0 and y != 0]
            # Wye loads have at most three branches, so a winding with a neutral can need two.
            for k in range(0, len(ph), 3):
                load_id = f"{name}__ppm_{w + 1}" + (f"_{k // 3 + 1}" if k else "")
                notes.adjust(name, f"anti-float shunt at winding {w + 1} represented by load {load_id}")
                comps.append({
                    "id": load_id, "type": "Load", "cons": [_con(wdg["bus"], [n for n, _ in ph[k:k + 3]] + [0], name)],
                    "wiring": "wye", "y": [_c2a(y) for _, y in ph[k:k + 3]],
                })

        comps.append({
            "id": name, "type": "Transformer",
            "cons": [_con(w["bus"], w["nodes"], name) for w in windings],
            "vector_group": f"{letters[0]}{letters[1]}{clock}",
            "n_winding_pairs": p,
            "nom_turns_ratio": _c2a(complex(r)),
            "v_winding_base": [w1["kv"] * 1e3, w2["kv"] * 1e3],
            "z_p": _c2a(z_p),
            "z_s": _c2a(z_s),
            "s_max": w1["kva"] * 1e3,
            "in_service": _in_service(dss),
        })
    return comps


def _branches(dss, name, phases, is_delta, notes):
    """Returns (bus, wiring, phase nodes, [(node_a, node_b)] for each load branch)."""
    bus = _bus_names(dss)[0]
    nodes = dss.CktElement.NodeOrder()
    if is_delta:
        if phases == 1:
            a, b = nodes[:2]
            if 0 in (a, b):
                # Connected between a phase and ground, e.g. if only one node was given.
                notes.adjust(name, "conn=delta with a grounded terminal, so wye")
                return bus, "wye", [a + b, 0], [(a + b, 0)]
            return bus, "delta", [a, b], [(a, b)]
        if phases == 2:
            raise ValueError(f"{name}: two phase delta loads aren't supported")
        ph = nodes[:phases]
        return bus, "delta", ph, [(ph[i], ph[(i + 1) % phases]) for i in range(phases)]
    neutral = nodes[phases]
    if phases == 1 and neutral in (1, 2, 3):
        # A single phase wye load between two phases is a phase to phase load.
        notes.adjust(name, "conn=wye between two phases, so delta")
        return bus, "delta", [nodes[0], neutral], [(nodes[0], neutral)]
    _star(neutral, name)
    return bus, "wye", list(nodes[:phases]) + [neutral], [(n, neutral) for n in nodes[:phases]]


def _star(node, elem_name):
    """Checks that a wye star point is on ground (node 0, G) or the neutral (node 4, N)."""
    if node not in (0, 4):
        raise ValueError(f"{elem_name}: a star point on node {node} isn't supported")
    return node


def _v_nom(kv, phases, is_delta):
    """Nominal voltage across each load branch: kV is line to line, except for single phase loads."""
    return kv * 1e3 / (math.sqrt(3) if phases > 1 and not is_delta else 1.0)


def _out_of_band(s, v, v_nom, v_min, v_max, v_low, i_mag):
    """Returns (y, i) for the voltage dependent part s of a load whose voltage v is outside (v_min, v_max].

    i_mag(v) is the magnitude of the current drawn by the part in band. Above v_max, OpenDSS uses a constant
    admittance, with current i_mag(v_max) at v_max. Below v_low, it uses the nominal constant admittance, and between
    v_low and v_min it linearly interpolates the current magnitude between those two models, with the angle following
    the voltage.
    """
    if s == 0:
        return 0j, 0j
    u = s / abs(s)
    if v > v_max:
        return u.conjugate() * i_mag(v_max) / v_max, 0j
    if v <= v_low:
        return s.conjugate() / v_nom ** 2, 0j
    i_low = abs(s) / v_nom ** 2 * v_low
    slope = (i_mag(v_min) - i_low) / (v_min - v_low)
    return u.conjugate() * slope, u * (i_mag(v_min) - slope * v_min)


def _loads(dss, node_vs, notes):
    comps = []
    load_mult = dss.Solution.LoadMult()
    for _ in _iterate(dss.Loads):
        if not dss.CktElement.Enabled():
            continue
        name = dss.CktElement.Name().lower()
        phases = dss.CktElement.NumPhases()
        is_delta = dss.Loads.IsDelta()
        bus, wiring, ph_nodes, branches = _branches(dss, name, phases, is_delta, notes)
        v_nom = _v_nom(dss.Loads.kV(), phases, is_delta)
        s_nom = (dss.Loads.kW() + 1j * dss.Loads.kvar()) * 1e3 * load_mult / phases
        p_nom, q_nom = s_nom.real, 1j * s_nom.imag
        v_min, v_max = dss.Loads.Vminpu() * v_nom, dss.Loads.Vmaxpu() * v_nom
        model = dss.Loads.Model()
        cvr = (dss.Loads.CVRwatts(), dss.Loads.CVRvars())
        if model == 4 and not all(e in (0, 1, 2) for e in cvr):
            notes.warn(name, f"load model 4 with CVR exponents {cvr} isn't supported; constant power used")
            model = 1
        if model not in (1, 2, 3, 4, 5, 6, 7, 8):
            notes.warn(name, f"load model {model} isn't supported; constant power used")
            model = 1

        v_low = float(_property(dss, name, "vlowpu")) * v_nom
        y, i, s = [], [], []
        for k, (a, b) in enumerate(branches):
            v = abs(_v(node_vs, bus, a) - _v(node_vs, bus, b))
            in_band = v_min < v <= v_max
            if not in_band and model not in (2, 8):
                notes.adjust(name, f"phase {k + 1} voltage of {v / v_nom:.4f} pu is outside (Vminpu, Vmaxpu], so its "
                                   "out of band model is used")
            y_b, i_b, s_b = 0j, 0j, 0j
            if model == 2:
                y_b = s_nom.conjugate() / v_nom ** 2
            elif model == 8:
                z_p, i_p, p_p, z_q, i_q, p_q = dss.Loads.ZipV()[:6]
                y_b = (p_nom * z_p + q_nom * z_q).conjugate() / v_nom ** 2
                i_b = (p_nom * i_p + q_nom * i_q) / v_nom
                s_b = p_nom * p_p + q_nom * p_q
                if not in_band:
                    notes.warn(name, f"phase {k + 1} ZIP load voltage is outside (Vminpu, Vmaxpu], which isn't "
                                     "handled")
            elif in_band:
                if model in (1, 6):
                    s_b = s_nom
                elif model in (3, 7):
                    s_b, y_b = p_nom, q_nom.conjugate() / v_nom ** 2
                elif model == 5:
                    i_b = s_nom / v_nom
                else:
                    # Exponential (CVR) model, with exponents 0, 1 or 2: constant power, current or admittance.
                    for part, e in [(p_nom, cvr[0]), (q_nom, cvr[1])]:
                        if e == 0:
                            s_b += part
                        elif e == 1:
                            i_b += part / v_nom
                        else:
                            y_b += part.conjugate() / v_nom ** 2
            elif model in (6, 7):
                # Out of band, P is a constant admittance at v_max or v_min (or nominal below v_low), and Q is a
                # constant admittance.
                v_p = v_max if v > v_max else v_nom if v <= v_low else v_min
                y_b = p_nom / v_p ** 2 + q_nom.conjugate() / v_nom ** 2
            else:
                # Out of band, models 3 and 4 behave like model 1. i_mag is the in band current magnitude.
                i_mag = (lambda vx: abs(s_nom) / v_nom) if model == 5 else (lambda vx: abs(s_nom) / vx)
                y_b, i_b = _out_of_band(s_nom, v, v_nom, v_min, v_max, v_low, i_mag)
            y.append(y_b)
            i.append(i_b)
            s.append(s_b)

        comp = {"id": name, "type": "Load", "cons": [_con(bus, ph_nodes, name)], "wiring": wiring}
        for key, vals in [("y", y), ("i", i), ("s", s)]:
            if any(vals):
                comp[key] = [_c2a(x) for x in vals]
        if not any(key in comp for key in ("y", "i", "s")):
            comp["s"] = [_c2a(0j) for _ in branches]
        comps.append(comp)
    return comps


def _capacitors(dss, notes):
    """Capacitors as constant admittance loads, with their step states applied."""
    comps = []
    for _ in _iterate(dss.Capacitors):
        if not dss.CktElement.Enabled():
            continue
        name = dss.CktElement.Name().lower()
        for prop in ["R", "XL"]:
            if any(float(x) != 0 for x in _property(dss, name, prop).strip("[] ").replace(",", " ").split()):
                notes.warn(name, f"{prop} isn't supported; ignored")
        phases = dss.CktElement.NumPhases()
        is_delta = dss.Capacitors.IsDelta()
        bus, wiring, ph_nodes, branches = _branches(dss, name, phases, is_delta, notes)
        states = dss.Capacitors.States()
        if not all(states):
            notes.adjust(name, f"step states {states} at the solution applied")
        q = dss.Capacitors.kvar() * 1e3 * sum(states) / len(states) / phases
        y = 1j * q / _v_nom(dss.Capacitors.kV(), phases, is_delta) ** 2
        comps.append({
            "id": name, "type": "Load", "cons": [_con(bus, ph_nodes, name)], "wiring": wiring,
            "y": [_c2a(y) for _ in branches],
        })
    return comps
