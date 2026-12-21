# OpenDSS converter (`epyjson.converters.opendss`)

Converts an OpenDSS circuit to e-JSON, using OpenDSSDirect.py (`pip install opendssdirect.py`; tested with 0.9.4).

```python
from epyjson.converters.opendss import from_dss_file, from_opendss

netw = from_dss_file("IEEE13Nodeckt.dss")  # Compiles and solves the file, then converts it.
netw = from_opendss()                      # Converts the solved circuit currently loaded in OpenDSSDirect.py.
```

or `python -m epyjson.converters.opendss <in.dss> <out.json>`.

The converter has been checked against OpenDSS by solving the converted networks with griphos: for the IEEE 13, 34,
37 and 123 node feeders, several 4 bus transformer cases, and the European and North American LV test cases, all node
voltages agree with OpenDSS's to 3e-7 pu or better (for the frozen reference networks described below, 7.5e-7 pu or
better; see the griphos-opendss repository).

## Modules

The converter has two parts, with different jobs:

- **`convert.py`: conversion.** `from_opendss()` translates whatever circuit is loaded in OpenDSS, as it is, into
  e-JSON, and `from_dss_file()` compiles and solves a file first. It doesn't change the circuit. It works for any solved
  circuit (within the supported elements), including ones with controls and voltage dependent loads, by taking a
  snapshot of the solution: wherever OpenDSS's behaviour depends on the solution (taps set by regulators, capacitor
  states, load models outside their voltage band, ...), the e-JSON represents what OpenDSS was doing at that solution.
  So the e-JSON reproduces that solution, but it isn't an equivalent model of the circuit: if it's changed, it won't
  respond as the OpenDSS circuit would. Everything else in this README, apart from
  [Frozen reference circuits](#frozen-reference-circuits), is about conversion.
- **`reference.py`: reference circuits.** `freeze_opendss_circuit()` changes the circuit loaded in OpenDSS so that it
  has nothing outside a plain power flow, which e-JSON can represent exactly: it fixes taps and capacitor states,
  disables controls, makes every load a ZIP load at all voltages, and so on. `write_reference()` then saves the frozen
  circuit as a single OpenDSS script, converts that script to e-JSON (with `from_opendss()`), and writes OpenDSS's
  solution, checking that everything matches. The result is a pair of files that describe the same model, so they can
  be solved by OpenDSS and by an e-JSON solver and compared exactly, with no snapshot involved. This is what the
  opendss-reference-networks repository is made with.

So `convert.py` answers "what is this OpenDSS circuit, as e-JSON, at its solution?", and `reference.py` answers "give
me an OpenDSS circuit and an e-JSON network that are the same model". `reference.py` uses `convert.py`, and for a frozen
circuit the conversion is direct: there's nothing left to snapshot, except the taps, which go into the transformers'
turns ratios. `_util.py` has helpers used by both, and `__main__.py` is the command line tool.

## The e-JSON is a snapshot of the OpenDSS solution

The circuit must have been solved in OpenDSS: the e-JSON represents the circuit at that solution, rather than a
faithful translation of the OpenDSS model. OpenDSS's control and voltage dependent behaviour is frozen there:

- **Transformer taps** at the solution, e.g. set by regulator controls, are baked into `nom_turns_ratio`. The tap
  fields aren't written, and regulator controls aren't represented.
- **Capacitor step states** at the solution are applied, and capacitor controls aren't represented.
- **Load phases outside the voltage band** at the solution are converted to the model that OpenDSS uses there (see
  [Loads](#loads)).

So the e-JSON reproduces OpenDSS's solution, but if it's then changed (e.g. its loads scaled), it won't respond as the
OpenDSS circuit would: taps and capacitors stay fixed, and load phases keep the model that applied at the original
solution.

The frozen settings depend on how well OpenDSS converged. Its default tolerance is 1e-4 pu; for a close snapshot,
solve with e.g. `set tolerance=1e-10 maxiterations=100` and use `from_opendss()`. A warning is recorded if the OpenDSS
solution hasn't converged.

## Frozen reference circuits

For comparing solvers, it's better to have a circuit that OpenDSS and the e-JSON represent identically, with nothing
outside a plain power flow. `freeze_opendss_circuit()` modifies the loaded circuit to make it so, and
`write_reference(dss_path, out_dir)` writes such a frozen circuit as both OpenDSS files and e-JSON:

```python
from epyjson.converters.opendss import write_reference

# Writes refs/ieee13/dss/Master.dss and refs/ieee13/ieee13.json.
write_reference("IEEE13Nodeckt.dss", "refs/ieee13")
```

`freeze_opendss_circuit()` solves the circuit (with a tolerance of 1e-10 by default), and then:

- sets transformer taps and capacitor states explicitly to their solved values, disables control elements
  (RegControl, CapControl, SwtControl, InvControl, ExpControl, StorageController) and sets the control mode to off,
  so there are no control loops outside the power flow;
- disables fully open elements (partly open ones raise an error), since e-JSON can only represent elements that are
  entirely in or out of service;
- makes each load a ZIP load (model 8), with the ZIP fractions of its model's in band behaviour (as in the table in
  [Loads](#loads)), and the voltage band disabled (`vminpu=0 vmaxpu=10 vlowpu=0`), so that OpenDSS uses the ZIP model
  at all voltages (checked to 1e-9). The load multiplier is baked into kW and kvar. Model 4 loads with CVR exponents
  other than 0, 1 or 2 become constant power loads;
- sets Vsource angles to 0;
- replaces each transformer's anti-float shunts with explicit constant impedance loads,
  `<transformer>__ppm_<winding>_<node>`, with the same admittances, and sets `ppm_antifloat=0`; so the e-JSON has the
  same loads as OpenDSS, rather than ones added by the converter;
- reduces load shapes, which aren't used in a snapshot power flow, to a single point (otherwise `save circuit` writes
  all their data);

and re-solves. It returns a list of the changes. Loads that were outside the voltage band in the original circuit now
behave differently, so the solution differs from the original's.

`write_reference()` compiles the circuit at `dss_path`, freezes it, and saves it with OpenDSS's `save circuit` to
`<out_dir>/dss`. `save circuit` only writes explicitly set properties, which is why the freeze sets taps, capacitor
states and loads' kW and kvar explicitly, and disables open elements. It also leaves bus voltage bases to a commented
out `CalcVoltageBases`, so `write_reference()` adds explicit `SetkVBase` commands. `save circuit` writes a `Master.dss`
that redirects to a file for each class (and, if there are energy meters, files for the elements in each meter's zone,
in subdirectories), so `write_reference()` makes them into a single `<out_dir>/dss/Master.dss`:

- the redirected files are inlined, except for energy meters and monitors, which don't affect the power flow;
- objects that just re-declare OpenDSS's built-in objects (default growth shapes, spectra, TCC curves and load shape)
  are dropped;
- bus coordinates are inlined as `SetBusXY` commands, for the circuit's buses.

Then it:

- compiles the saved circuit, checks that it has no solution (so the solve is from cold), solves it, and checks that it
  reproduces the frozen circuit's solution (to 1e-8 pu by default) and voltage bases;
- writes OpenDSS's solution to `<out_dir>/<name>.opendss.json`: by bus, the phases, `v_base` and voltages (line to
  ground, in V), as for e-JSON nodes, with the OpenDSS version, tolerance, convergence and iteration count;
- converts it to e-JSON, checks that no node has voltages (which would give a solver a warm start), and writes
  `<out_dir>/<name>.json`, where name is out_dir's last component, with `epyjson.dump_pretty` and floats at full
  precision (`float_precision=None`; by default it rounds them to 9 significant figures), so that the e-JSON matches the
  OpenDSS script. The OpenDSS solution is written at full precision too.
  The top level `user_data` records the changes from the original circuit under `opendss_reference` (`source`,
  `description`, `changes` and `opendss_iterations`), as well as the conversion under `opendss_conversion`.

Apart from the Vsource (an infeeder, an internal node and an impedance line in e-JSON), the elements in the OpenDSS
files and the components in the e-JSON then correspond one to one, and nothing in the conversion depends on the
solution except the taps, which are in `nom_turns_ratio`.

The opendss-reference-networks repository has reference networks made this way from the OpenDSS test cases.

## What's recorded in the e-JSON

The top level `user_data` has an `opendss_conversion` object, recording:

- `converter`: `epyjson.converters.opendss`;
- `method`: notes on how OpenDSS circuits are represented, summarising the sections below;
- `opendss_solution`: the OpenDSS solution that the e-JSON is a snapshot of: `converged`, `tolerance`, `iterations` and
  `load_mult`;
- `adjustments`: each adjustment made for a particular element, as `{"element": ..., "note": ...}`, e.g. a baked in
  tap, an out of band load phase, a wiring change, an open line or an anti-float shunt;
- `warnings`: each element that's skipped or only approximately represented, in the same form. These are also issued
  as Python warnings.

## Changes to the circuit

### Naming and buses

- Element IDs are OpenDSS's full names, in lower case (e.g. `line.650632`, `load.671`), and node IDs are bus names.
  Elements added by the converter have IDs containing `__` (see below).
- The e-JSON is version 2.0.0 (`ejson_version`).
- Bus nodes 1, 2, 3 and 4 are phases A, B, C and N; other nodes are skipped (warning). Node 0 (ground) is G, which is
  listed in a node's phases if anything connects to it there.
- Wye connections list their star point explicitly: G for OpenDSS node 0, or N for node 4, which is a real neutral
  node, not grounded. A star point on any other node isn't supported (an error).
- Voltages are line to ground (`voltage_type` `lg`), and each node's `v_base` is the bus's kVBase. A bus without a
  kVBase uses its largest voltage magnitude at the solution (warning).
- Bus coordinates, if defined, are written as `xy`.

### Vsources

Each Vsource is an ideal `Infeeder`, with star point G, on an added node `<bus>__<vsource>`, connected to its bus by
an added line `<vsource>__z` whose impedance matrix is the Vsource's internal impedance (from its YPrim). `v_setpoint`
is the line to ground voltage, `basekV x pu` (divided by sqrt(3) for multi-phase sources). The Vsource's angle isn't
represented (warning), so the e-JSON's voltage angles are offset by it.

### Lines and switches

- Each line is a pi model taken from OpenDSS's primitive admittance matrix (YPrim): `length` 1, `z_matrix` the series
  impedance matrix in Ohms, and `y_shunt_matrix` the total shunt admittance matrix in S (if non-zero). This captures
  line codes, geometries, units, frequency and earth models without re-deriving them, but the original line codes and
  lengths aren't kept.
- Lines with explicit neutral conductors (e.g. four wire geometries with `reduce=no`) have N in their connections and
  matrices.
- Switches (`Switch=yes`) are lines with OpenDSS's switch impedance.
- A line with all the conductors at a terminal open has `in_service` false. OpenDSS zeroes an open line's YPrim, so its
  impedance is read with it temporarily closed, after which it's reopened. A line with only some conductors open is
  treated as closed (warning).
- Disabled lines (and other disabled elements) aren't written.

### Transformers

- Only two-winding transformers are supported; others are skipped (warning).
- The windings' turns ratio uses the winding voltages, adjusted for the taps: `kV` is line to line for multi-phase
  transformers (so a wye winding's voltage is `kV / sqrt(3)`), and the winding voltage for single phase ones.
- Each winding's resistance (`%R`, on its own kVA base) is in `z_p` or `z_s` for its own side, and the leakage
  reactance (`XHL`, on winding 1's kVA base) is split equally between them; bases use the tapped winding voltages.
- The vector group follows OpenDSS's conventions: delta-wye and wye-delta are `dyn1` and `ynd1` for `LeadLag=lag` (the
  default, ANSI), and clock 11 for `lead`. Single phase transformers have no phase shift.
- Magnetising branches (`%imag`, `%noloadloss`) aren't supported (warning).
- `v_winding_base` is the windings' `kV` values, and `s_max` is winding 1's kVA.

### Transformer anti-float shunts

OpenDSS adds a small admittance to ground at each transformer terminal conductor (`ppm_antifloat`, default 1 ppm), so
that windings without another ground reference don't float. It matters: it sets the common mode voltage of ungrounded
systems (e.g. a delta secondary), and gives the IEEE 37 and 123 node feeders a ground reference. It's the only
admittance to ground in a transformer's YPrim, so it's taken from the YPrim's row sums, and each winding's is written
as a constant admittance wye load to G, `<transformer>__ppm_<winding>` (an adjustment is recorded). This includes a
wye winding's neutral (node 4); a wye load has at most three branches, so the neutral's shunt is then in a second load,
`<transformer>__ppm_<winding>_2`.

### Capacitors

Capacitors are constant admittance loads, using their step states at the solution (assuming equal steps). Series `R`
and `XL` aren't supported (warning).

### Single phase wiring

e-JSON delta wiring is only used between two live terminals:

- OpenDSS `conn=delta` with a grounded terminal becomes wye, with star point G: e.g. `Bus1=832.1 Phases=1
  Conn=Delta`, which OpenDSS completes as nodes 1 and 0. (OpenDSS treats this exactly as the equivalent wye load.)
- OpenDSS `conn=wye` between two phases (e.g. `Bus1=bus.1.2 Phases=1 Conn=Wye`) becomes delta.

This applies to loads, capacitors and single phase transformer windings, and an adjustment is recorded.

### Loads

- `kW` and `kvar` are scaled by the solution's load multiplier, and split equally between the phases. A load's
  nominal voltage across each phase is `kV / sqrt(3)` for multi-phase wye loads, and `kV` for delta and single phase
  loads.
- Two phase delta loads aren't supported (an error).
- Within the voltage band, (Vminpu, Vmaxpu], the load models are represented by e-JSON's constant admittance (`y`),
  current (`i`) and power (`s`) components:

  | Model | Representation |
  | --- | --- |
  | 1: constant P and Q | `s` |
  | 2: constant impedance | `y` |
  | 3: constant P, quadratic Q | P in `s`, Q in `y` |
  | 4: exponential (CVR) | each of P and Q in `s`, `i` or `y` for exponents of 0, 1 or 2; other exponents aren't supported (constant power is used, with a warning) |
  | 5: constant current magnitude | `i` |
  | 6: constant P, fixed Q | `s` |
  | 7: constant P, fixed impedance Q | P in `s`, Q in `y` |
  | 8: ZIP | `y`, `i` and `s`, from the ZIPV fractions |

  Other models are treated as model 1 (warning).
- Outside the band, OpenDSS changes the load model. Its behaviour was measured with single load circuits, and each
  load phase that's outside the band at the solution is represented exactly, by constant current and constant
  admittance components (an adjustment is recorded):
  - Models 1, 3, 4 and 5 (models 3 and 4 behave exactly like model 1 here):
    - above Vmaxpu, a constant admittance, continuous in current at Vmaxpu;
    - between Vlowpu and Vminpu, the current magnitude is interpolated linearly between its value at Vminpu and that
      of the nominal constant admittance at Vlowpu, with the angle following the voltage;
    - below Vlowpu, the nominal constant admittance.
  - Models 6 and 7: P is a constant admittance at Vmaxpu above the band, at Vminpu below it, and the nominal one below
    Vlowpu; Q is a constant admittance.
  - ZIP (model 8) loads outside the band aren't handled (warning).
- OpenDSS may not converge for a model 6 load very close to Vminpu, where its Q jumps between constant power and
  constant admittance.

### Unsupported elements

Enabled circuit elements of other classes (e.g. Generator, PVSystem, Storage, Reactor, Fault, ISource) are skipped
(warning). Controls and meters (RegControl, CapControl, SwtControl, EnergyMeter, Monitor, Fuse, Recloser, Relay) are
ignored, since their effects are frozen in the solution.

## Side effects on OpenDSS

- `from_dss_file` disables OpenDSS's editor (`AllowEditor(False)`), since `show` commands in circuit scripts otherwise
  try to start one, which raises an error. It also restores the working directory, which compiling changes to the
  file's directory.
- Converting an open line closes and reopens it, rebuilding OpenDSS's Y matrix, but doesn't re-solve the circuit.
