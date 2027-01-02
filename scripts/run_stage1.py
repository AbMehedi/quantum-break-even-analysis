"""Stage 1: break-even power, energy and carbon for P450 and FeMoco from published data."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from qbreakeven import advantage, analysis, inputs, model, plots
from qbreakeven.plots import RATES

IMG, OUT = Path("docs/images"), Path("results/stage1")

cfg = inputs.load()
G_LO, G_HI = cfg["grid_g_per_kwh"]["range"]


def num(x, _=None):
    return f"{x:,.0f}" if x >= 10 else f"{x:.2g}"


def save_csv(name, rows):
    with open(OUT / name, "w", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(rows)


def save_fig(fig, name):
    fig.savefig(IMG / name, dpi=170, facecolor="white"); plt.close(fig)


def table(rows, cols):
    head = "| " + " | ".join(cols) + " |\n| " + " | ".join("---" for _ in cols) + " |\n"
    return head + "\n".join("| " + " | ".join(str(r[c]) for c in cols) + " |" for r in rows)


def rng(lo, hi):
    return num(lo) if num(lo) == num(hi) else f"{num(lo)} to {num(hi)}"


def main():
    IMG.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    kwh, get = analysis.energies(cfg), analysis.machines(cfg)

    machines = analysis.machine_rows(cfg); save_csv("machines.csv", machines)

    # Every classical cost, with its accuracy class
    def target(c, alg, p=1e-3):
        return [model.breakeven_mw_per_qubit(e, get[c["system"], alg, p]) for e in kwh[c["id"]]]
    save_csv("classical.csv", [dict(id=c["id"], system=c["system"], accuracy=c["accuracy"], low_kwh=round(kwh[c["id"]][0], 1), high_kwh=round(kwh[c["id"]][1], 1),
                                    bliss_low_mw=target(c, "BLISS-THC")[0], bliss_high_mw=target(c, "BLISS-THC")[1],
                                    sa_low_mw=target(c, "DFTHC+SA")[0], sa_high_mw=target(c, "DFTHC+SA")[1]) for c in cfg["classical"]])

    # One table and one figure each; notebooks/figures.ipynb shows the same steps
    be = analysis.breakeven(cfg); save_csv("breakeven.csv", be); save_fig(plots.breakeven(be, analysis.power(cfg)), "breakeven-power.png")
    en = analysis.energy(cfg); save_csv("energy.csv", en); save_fig(plots.energy(en), "energy-per-answer.png")
    lad = analysis.ladder(cfg); save_csv("p450_ladder.csv", lad); save_fig(plots.ladder(lad), "p450-size.png")
    # Question 2; notebooks/advantage.ipynb shows the same steps
    by_shape = {n: advantage.sample(cfg, n) for n in advantage.SHAPES}; adv = by_shape["log-even"]
    curves = advantage.curves(adv); save_csv("advantage_curves.csv", curves)
    for s in ("P450", "FeMoco"): save_fig(plots.advantage(curves, s, cfg["advantage"]["hardware"]), f"advantage-{s.lower()}.png")
    levels = advantage.summary(adv); save_csv("advantage_levels.csv", levels)
    chances = advantage.hardware(cfg, by_shape); save_csv("advantage_hardware.csv", chances)
    rank = advantage.ranking(cfg, "P450") + advantage.ranking(cfg, "FeMoco"); save_csv("target_ranking.csv", rank); save_fig(plots.ranking(rank), "target-ranking.png")

    # Summary page
    f = lambda v: num(float(f"{v:.2g}"))
    t1 = [{"System": b["system"], "Classical method": b["classical"], "Convergence": b["convergence"], "Break-even, mW per qubit": rng(float(f"{b['low_mw']:.2g}"), float(f"{b['high_mw']:.2g}"))}
          for b in be if b["error_rate"] == 1e-3]
    t2 = [{"System": s, "Method": lab, "Energy, kWh": f"{f(lo)} to {f(hi)}", "Clean grid, kg CO2e": f"{f(model.carbon_kg(lo, G_LO))} to {f(model.carbon_kg(hi, G_LO))}",
           "Dirty grid, kg CO2e": f"{f(model.carbon_kg(lo, G_HI))} to {f(model.carbon_kg(hi, G_HI))}"} for s, lab, lo, hi in ((r["system"], r["method"], r["low_kwh"], r["high_kwh"]) for r in en)]
    sig = lambda lo, hi: rng(float(f"{lo:.2g}"), float(f"{hi:.2g}"))
    cols = lambda c: {"Energy, kWh": sig(*kwh[c["id"]]), "Target, BLISS-THC, mW": sig(*target(c, "BLISS-THC")), "Target, DFTHC+SA, mW": sig(*target(c, "DFTHC+SA"))}
    span = []
    for s in ("P450", "FeMoco"):
        use = [c for c in inputs.baselines(cfg, s) if not c.get("superseded")]
        lo, hi = min(use, key=lambda c: kwh[c["id"]][0]), max(use, key=lambda c: kwh[c["id"]][1])
        best = next(c for c in use if c.get("best_supported"))
        for name, c, k in (("Low", lo, 0), ("Best supported", best, None), ("High", hi, 1)):
            pick = lambda v: sig(*v) if k is None else num(float(f"{v[k]:.2g}"))
            span.append({"System": s, "Case": name, "Method": c["label"], "Class": c["accuracy"], "Energy, kWh": pick(kwh[c["id"]]),
                         "Target, BLISS-THC, mW": pick(target(c, "BLISS-THC")), "Target, DFTHC+SA, mW": pick(target(c, "DFTHC+SA"))})
    t4 = [{"System": c["system"], "Method": c["label"], "Why it is only a bound": f"Error: {c['error']}. Scope: {c['scope']}", **cols(c)} for c in inputs.bounds_only(cfg)]
    # Question 1: state preparation, repeated runs and factories
    sp_in = cfg["state_preparation"]; (p_lo, p_hi), n, k95 = sp_in["toffoli"], sp_in["runs"], sp_in["confidence_stretch"]
    cases = {"P450": [("One run", 1, 0, 0, 1), ("Two runs", 2, 0, 0, 1)],
             "FeMoco": [("One run, no preparation", 1, 0, 0, 1), ("One run with preparation", 1, p_lo, p_hi, 1),
                        ("Two runs with preparation", n, p_lo, p_hi, 1), ("95% confidence", n, p_lo, p_hi, k95)]}
    over = []
    for s in cases:
        low_e = min(kwh[c["id"]][0] for c in inputs.baselines(cfg, s))
        best_e = kwh[next(c["id"] for c in inputs.baselines(cfg, s) if c.get("best_supported"))]
        for fac in (4, 8):
            for alg in ("BLISS-THC", "DFTHC+SA"):
                q = next(q for q in cfg["quantum"] if q["system"] == s and q["label"] == alg)
                base = None
                for name, runs, pl, ph, stretch in cases[s]:
                    a, b = (model.full_run(q["toffoli"], q["logical_qubits"], 1e-3, p, stretch, fac) for p in (pl, ph))
                    va, vb = (m.physical_qubits * m.hours * runs for m in (a, b)); base = base or va
                    over.append(dict(system=s, algorithm=alg, factories=fac, case=name, cost_low=va / base, cost_high=vb / base,
                                     us_per_toffoli=a.hours * 3.6e9 / (q["toffoli"] * stretch + pl), physical_qubits=b.physical_qubits, total_hours=b.hours * runs,
                                     strict_low_mw=model.breakeven_mw_per_qubit(low_e, b, runs), strict_high_mw=model.breakeven_mw_per_qubit(low_e, a, runs),
                                     best_low_mw=model.breakeven_mw_per_qubit(best_e[0], b, runs), best_high_mw=model.breakeven_mw_per_qubit(best_e[1], a, runs)))
    save_csv("overheads.csv", over)
    def over_table(fac):
        return [{"System": o["system"], "Algorithm": o["algorithm"], "Case": o["case"], "Cost against one bare run": sig(o["cost_low"], o["cost_high"]) + " times",
                 "Target, cheapest classical, mW": sig(o["strict_low_mw"], o["strict_high_mw"]), "Target, best supported, mW": sig(o["best_low_mw"], o["best_high_mw"])}
                for o in over if o["factories"] == fac]
    t5, t6 = over_table(4), [r for r in over_table(8) if r["Case"] in ("Two runs", "95% confidence")]
    pct = lambda v: "0%" if v == 0 else "under 1%" if v < .01 else "100%" if v == 1 else "over 99%" if v > .99 else f"{v:.0%}"
    def chance_table(s):
        out = []
        for l in (l for l in levels if l["system"] == s):
            row = {"Classical method": l["classical"], "Algorithm": l["algorithm"], "Qubit error": RATES[l["error_rate"]]}
            for c in chances:
                if all(c[k] == l[k] for k in ("system", "classical", "algorithm", "error_rate")):
                    lo, hi = pct(c["chance_low"]), pct(c["chance_high"]); mark = " (undecided)" if c["verdict"] == "undecided" else ""
                    row[c["hardware"]] = (lo if lo == hi else f"{lo} to {hi}") + mark
            out.append(row)
        return table(out, list(out[0]))
    t7 = [{"System": l["system"], "Classical method": l["classical"], "Algorithm": l["algorithm"], "Qubit error": RATES[l["error_rate"]],
           **{n: num(float(f"{l[k]:.2g}")) for n, k in (("95% chance, mW", "p95_mw"), ("50% chance, mW", "p50_mw"), ("5% chance, mW", "p05_mw"))}} for l in levels]
    hw = [{"Hardware": h["label"], "Power per qubit, mW": rng(*h["mw"]), "What it counts": h["counts"], "Source": h["source"]} for h in cfg["advantage"]["hardware"]]
    t3 = [{"System": x["system"], "Algorithm": x["method"], "Qubit error": RATES[x["error_rate"]], "Physical qubits, millions": f"{x['physical_qubits']/1e6:.2f}", "Hours": f"{get[x['system'], x['method'], x['error_rate']].hours:.1f}"} for x in machines]
    Path("docs/results.md").write_text(f"""# Stage 1 results (preliminary)

Generated by `scripts/run_stage1.py` from `configs/inputs.yaml`. Do not edit by hand. **Not citable:** some inputs are still secondary or stand-ins; see [Data and evidence](data.md). For what these numbers mean, see [Discussion](discussion.md).

## How low is classical energy at the same accuracy?

The target is 1.6 mHa. Only methods near the target, or extrapolated or projected to it (class B), are used here. **No method is in class A:** none has both a strictly bounded error at the target and a fully known cost. Classes are defined in [Data and evidence](data.md#accuracy-classes). Targets are power per physical qubit at 0.1% qubit error and one run.

{table(span, list(span[0]))}

"Low" is the strictest test for quantum. The DMRG projection without extrapolation is left out of "High", because cheaper methods now reach similar accuracy.

**Bounds only (class C).** These do not support any conclusion, because they miss the target, have no reported error, or count only part of the work.

{table(t4, list(t4[0]))}

## What do state preparation and repeated runs change?

The targets above assume one perfect run. A real calculation must first prepare a good starting state, and it repeats the run to be confident in the answer. For FeMoco, Berry et al. (2025) give both costs. **95% confidence** is their full procedure: two runs, each about 1.7 times longer, for an interval of ±1 mHa. For P450 no preparation cost was found, so its targets here are too easy.

{table(t5, list(t5[0]))}

These cover one candidate state. Checking all 35 candidates in Berry et al. would cost 35 times more. The classical costs leave out that search too.

**With eight factories instead of four.** More magic-state factories add qubits but shorten the run. We stop at eight: with 16, a Toffoli gate would be needed every 8 to 9 microseconds, faster than the 10 microseconds usually assumed for decoding and reacting.

{table(t6, list(t6[0]))}

## Power target

![Break-even power per physical qubit for each classical method](images/breakeven-power.png)

At 0.1% qubit error with BLISS-THC and one phase-estimation run:

{table(t1, list(t1[0]))}

## Energy and operational carbon per answer

![Energy per answer for classical and quantum methods](images/energy-per-answer.png)

Clean grid is {G_LO} g CO2e/kWh and dirty grid is {G_HI}. Manufacturing emissions are not included.

{table(t2, list(t2[0]))}

## P450 problem size

![Break-even power against P450 active-space size](images/p450-size.png)

## How likely is a quantum advantage?

Each curve shows how often quantum uses less energy, over {cfg["advantage"]["samples"]:,} random combinations of the published ranges. This is the **share of sampled combinations, not a real-world probability**. Each classical method, algorithm and error rate has its own curve, because averaging them would mean guessing which one people will use. The steps are in `notebooks/advantage.ipynb`.

![FeMoco: chance of quantum advantage against hardware power](images/advantage-femoco.png)

![P450: chance of quantum advantage against hardware power](images/advantage-p450.png)

Published hardware levels:

{table(hw, list(hw[0]))}

**FeMoco**, chance across each hardware range:

{chance_table("FeMoco")}

**P450.** These chances are too high, because no state-preparation cost was found and the confidence stretch is left out:

{chance_table("P450")}

"Undecided" means the chance is not clearly above 95% or below 5% across the whole hardware range, or that this changes when the inputs follow a different distribution shape.

**Power needed for a given chance:**

{table(t7, list(t7[0]))}

## What moves the power target

![Ranking of inputs by their effect on the power target](images/target-ranking.png)

## Quantum machines used

All on one surface-code model: 1 microsecond cycle, four magic-state factories, 10% failure budget.

{table(t3, list(t3[0]))}
""")
    for r in t1 + t2: print(*r.values(), sep=" | ")
    for r in lad: print(r["space"], r["orbitals"], r["error_rate"], round(r["breakeven_mw"], 3))
    for r in rank: print(*r.values())


if __name__ == "__main__":
    main()
