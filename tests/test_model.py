import pytest

from qbreakeven import inputs, model, p450

needs_data = pytest.mark.skipif(not p450.ROOT.exists(), reason="run `make data` first")


@pytest.mark.parametrize("error_rate, qubits, hours", [(1e-3, 4.6e6, 73), (1e-5, 0.5e6, 25)])
def test_reproduces_goings_p450(error_rate, qubits, hours):
    m = model.surface_code(7.8e9, 1434, error_rate)
    assert m.physical_qubits == pytest.approx(qubits, rel=0.03)
    assert m.hours == pytest.approx(hours, rel=0.03)


def test_break_even_power_makes_energies_equal():
    m = model.Machine(1_000_000, 10.0, 25)
    mw = model.breakeven_mw_per_qubit(500.0, m, runs=2)
    assert mw == pytest.approx(25.0)
    assert model.quantum_kwh(m, mw / 1e3, runs=2) == pytest.approx(500.0)


def test_classical_energy_and_carbon():
    assert model.classical_kwh({"core_hours": [1000, 2000]}, (4, 10)) == (4, 20)
    assert model.classical_kwh({"node_hours": [10, 10], "watts_per_node": [500, 1000]}, (4, 10)) == (5, 10)
    assert model.carbon_kg(100, 500) == 50


def test_entry_watts_replace_the_general_range():
    assert model.classical_kwh({"core_hours": [1000, 2000], "watts_per_core": [3, 5]}, (4, 10)) == (3, 10)


def test_zhai_dmrg_matches_hand_calculation():
    cfg = inputs.load()
    c = next(c for c in cfg["classical"] if c["id"] == "femoco_zhai_dmrg")
    # Table 17: 2 sweeps at 317,440 plus 4 sweeps at each smaller bond dimension
    reverse = [113066, 113812, 79026, 62985, 52374, 33928, 26117, 19116, 13918, 9413, 6102, 3671]
    assert 2 * 317440 + 4 * sum(reverse) == pytest.approx(c["core_hours"][0], rel=1e-5)
    assert model.classical_kwh(c, (1, 1)) == pytest.approx((18275, 23536), rel=1e-3)


def test_class_c_is_never_a_baseline():
    cfg = inputs.load()
    assert {c["accuracy"] for c in inputs.baselines(cfg)} <= {"A", "B"}
    assert {c["id"] for c in inputs.baselines(cfg)}.isdisjoint(c["id"] for c in inputs.bounds_only(cfg))
    for system in ("P450", "FeMoco"):
        assert sum(bool(c.get("best_supported")) for c in inputs.baselines(cfg, system)) == 1


@pytest.mark.parametrize("change", [{"accuracy": None}, {"accuracy": "D"}, {"source": ""}, {"core_hours": [5, 1]}, {"node_hours": [1, 1]}])
def test_bad_classical_input_is_rejected(change):
    good = inputs.load()["classical"][0]
    with pytest.raises(ValueError, match=good["id"]):
        inputs.check_classical({**good, **change})


def test_matches_low_et_al_femoco():
    m = model.surface_code(9.99e8, 1459, 1e-3)
    assert m.physical_qubits == pytest.approx(4.5e6, rel=0.05)
    assert m.hours == pytest.approx(8.6, rel=0.05)


def test_factory_search_matches_openfermion():
    """The same search at 4 factories must give OpenFermion's own answer."""
    from openfermion.resource_estimates.surface_code_compilation import physical_costing as pc

    best = min((c for f in pc.iter_known_factories(1e-3) for d in range(7, 35, 2)
                if (c := pc.AlgorithmParameters(1e-3, model.timedelta(microseconds=1), d, f, 1.7e9, 999, 4, 0.5).estimate_cost()).algorithm_failure_probability <= 0.1),
               key=lambda c: c.physical_qubit_count * c.duration)
    four, eight = model.surface_code(1.7e9, 999, 1e-3), model.surface_code(1.7e9, 999, 1e-3, factories=8)
    assert best.physical_qubit_count == four.physical_qubits
    assert eight.physical_qubits > four.physical_qubits and eight.hours < 0.6 * four.hours


def test_confidence_stretch_reproduces_berry_total():
    sp = inputs.load()["state_preparation"]
    one_rms_run = 3.141592653589793 / 2 * 781.8172 / 1e-3 * 16923
    total = sp["runs"] * (one_rms_run * sp["confidence_stretch"] + sp["toffoli"][0])
    assert total == pytest.approx(7.27e10, rel=0.01)


def test_preparation_adds_run_time():
    bare, full = model.full_run(9.99e8, 1459, 1e-3), model.full_run(9.99e8, 1459, 1e-3, prep_toffoli=7.33e8)
    assert full.hours / bare.hours == pytest.approx(1.734, rel=0.01)


@needs_data
def test_openfermion_reproduces_published_p450_tables():
    rows = p450.load_rows()
    assert len(rows) == 447
    for row in rows:
        toffoli, qubits = p450.recompute(row)
        assert qubits == row.logical_qubits, row
        assert toffoli == pytest.approx(row.toffoli, rel=0.05), row


def test_breakeven_rows_match_hand_calculation():
    from qbreakeven import analysis

    row = next(r for r in analysis.breakeven(inputs.load()) if r["classical"] == "DMRG series, Zhai 2026" and r["error_rate"] == 1e-3)
    m = model.surface_code(4.3e9, 1512, 1e-3)
    assert row["low_mw"] == pytest.approx(2768994 * 6.6 / 1e3 / (m.physical_qubits * m.hours) * 1e6)


def ends(**high):
    """One sample: every input at its low end, except those given."""
    import numpy as np
    from qbreakeven import advantage

    return {k: np.array([high.get(k, 0.0)]) for k in advantage.NAMES}


@pytest.mark.parametrize("cid, algorithm, factories", [("femoco_zhai_dmrg", "BLISS-THC", 4), ("femoco_afqmc", "DFTHC+SA", 8)])
def test_sampled_target_matches_full_run(cid, algorithm, factories):
    from qbreakeven import advantage

    cfg = inputs.load()
    c = next(c for c in cfg["classical"] if c["id"] == cid)
    q = next(q for q in cfg["quantum"] if (q["system"], q["label"]) == ("FeMoco", algorithm))
    sp = cfg["state_preparation"]
    m = model.full_run(q["toffoli"], q["logical_qubits"], 1e-3, sp["toffoli"][1], sp["confidence_stretch"], factories)
    expected = model.breakeven_mw_per_qubit(model.classical_kwh(c, (1, 1))[0], m, runs=2)
    got = advantage.targets(cfg, c, algorithm, 1e-3, ends(prep=1, stretch=1, factories=(factories - 4) / 4))
    assert got[0] == pytest.approx(expected, rel=1e-6)


def test_slow_decoding_sets_the_run_time():
    from qbreakeven import advantage

    cfg = inputs.load()
    c = next(c for c in cfg["classical"] if c["id"] == "p450_koh")
    m = model.surface_code(1.7e9, 999, 1e-3)
    hours = 1.7e9 * 63 / 3.6e9  # one 63 us reaction per Toffoli
    expected = 24471 * 3.7 / 1e3 / (2 * m.physical_qubits * hours) * 1e6
    assert advantage.targets(cfg, c, "BLISS-THC", 1e-3, ends(reaction=1))[0] == pytest.approx(expected, rel=1e-6)


def test_chance_counts_samples_above_the_hardware_power():
    import numpy as np
    from qbreakeven import advantage

    assert advantage.chance(np.array([1.0, 10.0, 100.0, 1000.0]), np.array([0.5, 50, 5000])).tolist() == [1, .5, 0]
    for shape in advantage.SHAPES.values():
        assert shape(np.array([0, 1.0]), 2, 50) == pytest.approx([2, 50])


def test_layout_grid_is_close_to_the_exact_model():
    import numpy as np
    from qbreakeven import advantage

    cfg, rng = inputs.load(), np.random.default_rng(0)
    c = next(c for c in cfg["classical"] if c["id"] == "femoco_zhai_dmrg"); sp = cfg["state_preparation"]
    u = {k: np.zeros(200) for k in advantage.NAMES} | {"prep": rng.random(200), "stretch": rng.random(200)}
    got = advantage.targets(cfg, c, "DFTHC+SA", 1e-3, u)
    for i in range(0, 200, 10):
        m = model.full_run(9.99e8, 1459, 1e-3, advantage.log_even(u["prep"][i], *sp["toffoli"]), advantage.log_even(u["stretch"][i], 1, sp["confidence_stretch"]))
        assert got[i] == pytest.approx(model.breakeven_mw_per_qubit(model.classical_kwh(c, (1, 1))[0], m, 2), rel=.08)


@needs_data
def test_ladder_inputs_match_the_dataset():
    best = p450.cheapest(p450.load_rows())
    for space, values in inputs.load()["p450_ladder_quantum"]["values"].items():
        r = best["oxo", space]
        assert values == [r.n_orb, r.toffoli, r.logical_qubits]
