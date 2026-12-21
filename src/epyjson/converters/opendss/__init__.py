"""Convert an OpenDSS circuit to e-JSON, using OpenDSSDirect.py (`pip install opendssdirect.py`).

The circuit must have been solved in OpenDSS, and the e-JSON is a snapshot of that solution, with OpenDSS's control
and voltage dependent behaviour frozen:

- transformer taps (e.g. set by regulator controls) are baked into the turns ratios;
- capacitor step states are applied;
- a load phase whose voltage is outside [Vminpu, Vmaxpu] at the solution is converted to the combination of constant
  current and constant admittance that OpenDSS uses there.

Solving the e-JSON network should then reproduce the OpenDSS solution. What the conversion does, and every adjustment
and warning for particular elements, is recorded in the top level user_data, under "opendss_conversion".

Supported: Vsource, Line (including switches), Load (models 1 to 8, with CVR exponents of 0, 1 or 2 for model 4),
Capacitor and two-winding
Transformer elements. Other enabled circuit elements are skipped with a warning.

Usage:

    from epyjson.converters.opendss import from_dss_file
    netw = from_dss_file("IEEE13Nodeckt.dss")

or `python -m epyjson.converters.opendss <in.dss> <out.json>`.
"""

from .convert import from_dss_file, from_opendss
from .reference import freeze_opendss_circuit, write_reference

__all__ = ["from_dss_file", "from_opendss", "freeze_opendss_circuit", "write_reference"]
