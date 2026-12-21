"""Helpers shared by the OpenDSS converter's modules."""

import math
import os

import numpy as np


_PHASES = {1: "A", 2: "B", 3: "C", 4: "N"}


def _complex_pairs(values):
    return [complex(re, im) for re, im in zip(values[0::2], values[1::2])]


def _c2a(c):
    return [c.real, c.imag]


def _node_voltages(dss):
    """Returns {(bus, node): V}, with node 0 (ground) at 0 V."""
    vs = {}
    for bus in dss.Circuit.AllBusNames():
        dss.Circuit.SetActiveBus(bus)
        for node, v in zip(dss.Bus.Nodes(), _complex_pairs(dss.Bus.Voltages())):
            vs[(bus, node)] = v
    return vs


def _v(node_vs, bus, node):
    return 0j if node == 0 else node_vs[(bus, node)]


def _phase(node, elem_name):
    """Maps an element's node to an e-JSON phase: node 0 (ground) is G."""
    if node == 0:
        return "G"
    if node not in _PHASES:
        raise ValueError(f"{elem_name}: can't map node {node} to an e-JSON phase")
    return _PHASES[node]


def _bus_names(dss):
    return [b.split(".")[0].lower() for b in dss.CktElement.BusNames()]


def _con(bus, nodes, elem_name):
    return {"node": bus, "phs": [_phase(n, elem_name) for n in nodes]}


def _in_service(dss):
    """False if every conductor at some terminal is open."""
    n_terms, n_conds = dss.CktElement.NumTerminals(), dss.CktElement.NumConductors()
    return not any(all(dss.CktElement.IsOpen(t, c) for c in range(1, n_conds + 1)) for t in range(1, n_terms + 1))


def _yprim(dss):
    y = np.array(_complex_pairs(dss.CktElement.YPrim()))
    n = int(round(math.sqrt(len(y))))
    return y.reshape(n, n)


def _ground_shunts(y):
    """Returns the admittances to ground at each terminal conductor of an element with primitive admittance matrix y:
    its row sums, ignoring round off (anti-float shunts are about 1e-6 of the largest admittance)."""
    sums = y.sum(axis=1)
    sums[np.abs(sums) <= 1e-12 * np.abs(y).max()] = 0
    return sums


def _iterate(collection):
    """Iterates over the elements of an OpenDSSDirect.py collection (Lines, Loads, ...), making each active."""
    i = collection.First()
    while i > 0:
        yield i
        i = collection.Next()


def _property(dss, elem_name, prop):
    dss.Text.Command(f"? {elem_name}.{prop}")
    return dss.Text.Result()


def _cmd(dss, command):
    """Runs an OpenDSS command, restoring the working directory, which some commands change."""
    cwd = os.getcwd()
    try:
        dss.Text.Command(command)
    finally:
        os.chdir(cwd)
