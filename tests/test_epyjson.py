import os
import pathlib
import tempfile

import epyjson as epj

test_netws_path = pathlib.Path(__file__).parent / 'test_data'


def test_quick_tests():
    ''' Test as much functionality as possible, mainly for crashes.'''
    netw = epj.EJson.read_from_file(test_netws_path / 'netw_generic_a.json')

    assert netw.component('nd1')['id'] == 'nd1'

    assert len(list(netw.components(ctype='Line'))) == 11

    assert len(list(netw.connections())) == 28

    assert len(list(netw.connections_between('nd1', 'tx1_2'))) == 1

    assert len(list(netw.connections_from('tx1_2'))) == 2

    visited, _ = netw.dfs(start='in1', pre_cb=lambda ejson, cur_comp, accum: (False, None))
    assert len(visited) == len(list(netw.components()))

    assert len(list(netw.neighbors('nd2'))) == 2

    netw_trim: epj.EJson = netw.clone()
    netw_trim.trim('ln10_11', stop_cb=lambda netw, c: c['id'] == 'nd10')
    assert len(list(netw_trim.components())) == len(list(netw.components())) - 4

    netw_trim: epj.EJson = netw.clone()
    netw_trim.trim('nd4', stop_cb=lambda netw, c: c['id'] == 'nd6')
    assert len(list(netw_trim.components())) == len(list(netw.components())) - 11

    netw_only: epj.EJson = netw.clone()
    netw_only.only('nd5', stop_cb=lambda netw, c: c['id'] == 'ln5_6')
    assert len(list(netw_only.components())) == 10

    netw_recon: epj.EJson = netw.clone()
    netw_recon.reconnect_elem('ld8', {'nd8': 'nd4'})
    assert next(iter(netw_recon.connections_from('ld8')))[1] == 'nd4'

    netw_rename: epj.EJson = netw.clone()
    netw_rename.rename()
    assert [c['id'] for c in netw_rename.components()] == [
        'infeeder_1', 'node_1', 'transformer_1', 'node_2', 'line_1', 'node_3', 'line_2', 'node_4', 'line_3', 'node_5',
        'line_4', 'node_6', 'line_5', 'node_7', 'line_6', 'node_8', 'load_1', 'line_7', 'node_9', 'load_2', 'node_10',
        'line_8', 'node_11', 'line_9', 'node_12', 'line_10', 'node_13', 'line_11', 'load_3'
    ]


def test_round_trip():
    netw_a = epj.EJson.read_from_file(test_netws_path / 'netw_generic_a.json')

    with tempfile.TemporaryDirectory() as tmpdir:
        tmpfile = os.path.join(tmpdir, 'temp.json')
        netw_a.write_to_file(tmpfile)
        netw_b = epj.EJson.read_from_file(tmpfile)

    assert netw_a.raw_ejson == netw_b.raw_ejson


def test_collapse():
    netw = epj.EJson.read_from_file(test_netws_path / 'netw_test_collapse.json')
    epj.collapse_elem(netw, 'ln3_4')
    assert set((x['id'] for x in netw.components())) == set(
        ('in1', 'nd1', 'tx1_2', 'nd2', 'ln2_3', 'nd3', 'ln4_5', 'nd5', 'ld5')
    )

    connected = [x[1] for x in netw.connections_from('ln4_5')]
    assert connected == ['nd3', 'nd5']


def test_reorder():
    netw = epj.EJson.read_from_file(test_netws_path / 'netw_test_reorder.json')
    netw.reorder('ld3')
    assert [x['id'] for x in netw.components()] == ['ld3', 'nd3', 'ln2_3', 'nd2', 'tx1_2', 'nd1', 'in1']
    tx_cons = [list(x[0:3]) for x in netw.connections_from('tx1_2')]
    assert tx_cons == [['tx1_2', 'nd1', 0], ['tx1_2', 'nd2', 1]]
    ln_cons = [list(x[0:3]) for x in netw.connections_from('ln2_3')]
    assert ln_cons == [['ln2_3', 'nd3', 0], ['ln2_3', 'nd2', 1]]


def test_make_radial():
    netw = epj.EJson.read_from_file(test_netws_path / 'netw_test_make_radial.json')
    epj.make_radial(netw, 'in1')
    assert [x['id'] for x in netw.components()] == ['in1', 'nd1', 'tx1_2', 'nd2', 'ln2_3', 'nd3', 'ln3_4', 'nd4']


def test_remove_unconnected():
    netw = epj.EJson.read_from_file(test_netws_path / 'netw_test_remove_unconnected.json')
    netw.remove_unconnected_nodes()
    assert [x['id'] for x in netw.components()] == ['in1', 'nd1']


def test_remove_not_live():
    netw = epj.EJson.read_from_file(test_netws_path / 'netw_test_remove_not_live.json')
    epj.remove_not_live(netw)
    assert [x['id'] for x in netw.components()] == ['in1', 'nd1']


def test_set_loads():
    netw = epj.EJson.read_from_file(test_netws_path / 'netw_generic_a.json')
    epj.set_balanced_loads(netw, 12.0 + 3.0j)
    assert netw.component('ld8')['s'] == [[4.0, 1.0], [4.0, 1.0], [4.0, 1.0]]
    epj.scale_loads(netw, 2.0)
    assert netw.component('ld8')['s'] == [[8.0, 2.0], [8.0, 2.0], [8.0, 2.0]]


def test_make_single_phased():
    netw = epj.EJson.read_from_file(test_netws_path / 'netw_test_make_single_phased.json')
    netw_sp = netw.clone()

    epj.make_single_phased(netw_sp)
    assert netw_sp.properties['voltage_type'] == 'lg'

    for con in netw_sp.connections():
        assert con[3]['phs'] == ['A']

    for n in netw_sp.components(nodes_only=True):
        assert n['phs'] == ['A']

    for tx in netw_sp.components(ctype='Transformer'):
        assert tx['vector_group'] == 'yy0'

    assert netw_sp.component('ld8')['s'] == [[1.0, 1.0]]
    assert netw_sp.component('ld9')['s'] == [[3.0, 1.0]]

    def close(a, b):
        return abs(complex(*a) - complex(*b)) < 1e-9

    assert close(netw_sp.component('ln2_3')['z'], [1.0, 1.1])
    assert close(netw_sp.component('ln2_3')['z0'], [1.0, 1.1])

    assert close(netw_sp.component('ln6_8')['z'], [6.0, 0.0])
    assert close(netw_sp.component('ln6_8')['z0'], [6.0, 0.0])

    assert close(netw_sp.component('ln11_12')['z'], [3.0, 3.15])
    assert close(netw_sp.component('ln11_12')['z0'], [3.0, 3.15])


def test_reduce_merge_strings():
    ''' Test reduce where there is a string of lines to merge.'''
    netw = epj.EJson.read_from_file(test_netws_path / 'netw_test_reduce_merge_strings.json')

    def get_imp(netw, z):
        return sum((complex(*x[z]) * x['length']) for x in netw.components('Line'))

    z_bef = get_imp(netw, 'z')
    epj.reduce_network(netw)
    z_aft = get_imp(netw, 'z')

    assert len(list(netw.components('Node'))) == 3
    assert len(list(netw.components('Transformer'))) == 1
    assert len(list(netw.components('Line'))) == 1
    assert len(list(netw.components('Load'))) == 1
    assert len(list(netw.components('Infeeder'))) == 1
    assert sum((x['length'] for x in netw.components('Line'))) == 3
    assert abs(z_bef - z_aft) < 1e-9


def test_reduce_remove_hanging():
    ''' Test reduce where there is a hanging spur.'''
    expected_before = set(('in1', 'nd1', 'nd2', 'nd3', 'nd4', 'tx1_2', 'ln2_3', 'ln2_4', 'ld3'))
    expected_after = set(('in1', 'nd1', 'nd2', 'nd3', 'tx1_2', 'ln2_3', 'ld3'))

    netw = epj.EJson.read_from_file(test_netws_path / 'netw_test_reduce_remove_hanging.json')
    assert set(x['id'] for x in netw.components()) == expected_before
    epj.reduce_network(netw)
    assert set(x['id'] for x in netw.components()) == expected_after


def test_reduce_merge_shorts():
    ''' Test reduce where there are short circuit lines.'''
    expected_before = set(('in1', 'nd1', 'nd2', 'nd3', 'nd4', 'tx1_2', 'ln2_3', 'ln2_4', 'ld3', 'ld4'))
    expected_after = set(('in1', 'nd1', 'nd2', 'tx1_2', 'ld3', 'ld4'))

    netw = epj.EJson.read_from_file(test_netws_path / 'netw_test_reduce_merge_shorts.json')
    assert set(x['id'] for x in netw.components()) == expected_before
    epj.reduce_network(netw)
    assert set(x['id'] for x in netw.components()) == expected_after


def test_reduce_merge_dups():
    netw = epj.EJson.read_from_file(test_netws_path / 'netw_test_reduce_merge_dups.json')
    epj.reduce_network(netw)
    lines = list(netw.components('Line'))
    assert len(lines) == 1
    line = lines[0]
    assert line['z'] == [0.5, 0.5]
    assert line['z0'] == [0.5, 0.5]


def test_reduce():
    netw = epj.EJson.read_from_file(test_netws_path / 'netw_test_reduce.json')
    assert len(list(netw.components('Line'))) == 11
    epj.reduce_network(netw)
    line_ids = list(x['id'] for x in netw.components('Line'))
    print(line_ids)
    assert set(line_ids) == set(('ln4_5', 'ln5_6', 'ln6_8', 'ln9_10', 'merge-1-line', 'merge-2-line'))
    assert len(list(netw.components())) == 19


def test_audit():
    netw = epj.EJson.read_from_file(test_netws_path / 'netw_generic_a.json')
    aud = epj.audit(netw)
    for section in aud.values():
        assert len(section['problems']) == 0, f'Problems: {section["problems"]}'


def _netw_with_zip_loads():
    ''' A network with a wye load with s, y and i components, a delta load with y and i components, and a capacitor with
    y components only.'''
    abcn = ['A', 'B', 'C', 'N']
    return epj.EJson({
        'ejson_version': '1.0.0', 'voltage_type': 'lg', 'components': [
            {'id': 'nd1', 'type': 'Node', 'phs': abcn, 'v_base': 230.0},
            {'id': 'ld_wye', 'type': 'Load', 'cons': [{'node': 'nd1', 'phs': abcn}], 'wiring': 'wye',
             's': [[1.0, 0.5], [2.0, 0.5], [3.0, 0.5]], 'y': [[0.1, 0.0], [0.2, 0.0], [0.3, 0.0]],
             'i': [[0.3, 0.0], [0.3, 0.0], [0.3, 0.0]]},
            {'id': 'ld_delta', 'type': 'Load', 'cons': [{'node': 'nd1', 'phs': ['A', 'B', 'C']}], 'wiring': 'delta',
             'y': [[0.1, 0.0], [0.1, 0.0], [0.1, 0.0]], 'i': [[0.2, 0.1], [0.2, 0.1], [0.2, 0.1]]},
            {'id': 'cap', 'type': 'Load', 'cons': [{'node': 'nd1', 'phs': abcn}], 'wiring': 'wye',
             'y': [[0.0, 0.03], [0.0, 0.03], [0.0, 0.03]]},
        ]
    })


def test_loads_with_y_and_i():
    def close(a, b):
        return all(abs(complex(*x) - complex(*y)) < 1e-12 for x, y in zip(a, b))

    # set_balanced_loads only sets constant power components; y and i components are unchanged.
    netw = _netw_with_zip_loads()
    epj.set_balanced_loads(netw, 12.0 + 3.0j)
    assert close(netw.component('ld_wye')['s'], [[4.0, 1.0]] * 3)
    assert close(netw.component('ld_wye')['y'], [[0.1, 0.0], [0.2, 0.0], [0.3, 0.0]])
    assert close(netw.component('ld_wye')['i'], [[0.3, 0.0]] * 3)
    assert 's' not in netw.component('cap')

    # scale_loads scales the power drawn by all components: s and i by factor, y by conj(factor).
    netw = _netw_with_zip_loads()
    epj.scale_loads(netw, 2.0 + 1.0j)
    assert close(netw.component('ld_wye')['s'], [[1.5, 2.0], [3.5, 3.0], [5.5, 4.0]])
    assert close(netw.component('ld_wye')['y'], [[0.2, -0.1], [0.4, -0.2], [0.6, -0.3]])
    assert close(netw.component('ld_wye')['i'], [[0.6, 0.3]] * 3)
    assert close(netw.component('cap')['y'], [[0.03, 0.06]] * 3)

    # make_single_phased preserves total power at the line to line voltage: wye y -> sum / 3, delta y -> sum, wye
    # i -> sum / sqrt(3), delta i -> sum.
    netw = _netw_with_zip_loads()
    epj.make_single_phased(netw)
    assert close(netw.component('ld_wye')['s'], [[6.0, 1.5]])
    assert close(netw.component('ld_wye')['y'], [[0.2, 0.0]])
    assert close(netw.component('ld_wye')['i'], [[0.9 / 3 ** 0.5, 0.0]])
    assert close(netw.component('ld_delta')['y'], [[0.3, 0.0]])
    assert close(netw.component('ld_delta')['i'], [[0.6, 0.3]])
    assert close(netw.component('cap')['y'], [[0.0, 0.03]])
    assert all(x['wiring'] == 'wye' for x in netw.components(ctype='Load'))


def test_make_single_phased_b0_chg():
    # z0 becomes z, so likewise the zero sequence charging susceptance becomes the positive sequence one.
    abc = ['A', 'B', 'C']
    netw = epj.EJson({
        'ejson_version': '1.0.0', 'voltage_type': 'lg', 'components': [
            {'id': 'nd1', 'type': 'Node', 'phs': abc, 'v_base': 230.0},
            {'id': 'nd2', 'type': 'Node', 'phs': abc, 'v_base': 230.0},
            {'id': 'ln1', 'type': 'Line', 'length': 1.0, 'z': [0.3, 0.6], 'z0': [0.9, 1.8], 'b_chg': 3e-6,
             'b0_chg': 1.5e-6, 'cons': [{'node': 'nd1', 'phs': abc}, {'node': 'nd2', 'phs': abc}]},
        ]
    })
    epj.make_single_phased(netw)
    line = netw.component('ln1')
    assert line['z0'] == line['z']
    assert 'b0_chg' not in line
    assert line['b_chg'] == 3e-6
