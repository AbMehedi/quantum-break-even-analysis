"""Stage 1: break-even power, energy and carbon for P450 and FeMoco from published data."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import yaml
from matplotlib.ticker import FuncFormatter
from SALib import ProblemSpec

from qbreakeven import model, p450

INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
BLUE, ORANGE = "#257de0", "#f47230"
SEQ = {1e-3: "#84b9f3", 1e-4: "#257de0", 1e-5: "#0f4a96"}
RATES = {1e-3: "0.1%", 1e-4: "0.01%", 1e-5: "0.001%"}
IMG, OUT = Path("docs/images"), Path("results/stage1")
plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.edgecolor": AXIS, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True})

cfg = yaml.safe_load(Path("configs/inputs.yaml").read_text())
WPC = tuple(cfg["watts_per_core"]["range"])
G_LO, G_HI = cfg["grid_g_per_kwh"]["range"]
OPT, MID, HIGH = (q["watts"] for q in cfg["qubit_power"])


def num(x, _=None):
    return f"{x:,.0f}" if x >= 10 else f"{x:.2g}"


def save_csv(name, rows):
    with open(OUT / name, "w", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)


def finish(fig, ax, name, title, sub):
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.62 / fig.get_figheight()))
    fig.text(0.015, 1 - 0.10 / fig.get_figheight(), title, fontsize=13, weight="bold", va="top")
    fig.text(0.015, 1 - 0.37 / fig.get_figheight(), sub, fontsize=9.5, color=INK2, va="top")
    fig.savefig(IMG / name, dpi=170, facecolor="white"); plt.close(fig)


def table(rows, cols):
    head = "| " + " | ".join(cols) + " |\n| " + " | ".join("---" for _ in cols) + " |\n"
    return head + "\n".join("| " + " | ".join(str(r[c]) for c in cols) + " |" for r in rows)


def rng(lo, hi):
    return num(lo) if num(lo) == num(hi) else f"{num(lo)} to {num(hi)}"


def main():
    IMG.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    kwh = {c["id"]: model.classical_kwh(c, WPC) for c in cfg["classical"]}

    # Machines, on one surface-code model
    machines = [dict(system=q["system"], method=q["label"], error_rate=p, m=model.surface_code(q["toffoli"], q["logical_qubits"], p))
                for q in cfg["quantum"] for p in RATES]
    save_csv("machines.csv", [dict(system=x["system"], method=x["method"], error_rate=x["error_rate"], physical_qubits=x["m"].physical_qubits,
                                   hours=round(x["m"].hours, 2), distance=x["m"].distance) for x in machines])
    get = {(x["system"], x["method"], x["error_rate"]): x["m"] for x in machines}

    # Break-even power per qubit, BLISS-THC
    be = [dict(system=c["system"], classical=c["label"], convergence=c["convergence"], error_rate=p,
               low_mw=model.breakeven_mw_per_qubit(kwh[c["id"]][0], get[c["system"], "BLISS-THC", p]),
               high_mw=model.breakeven_mw_per_qubit(kwh[c["id"]][1], get[c["system"], "BLISS-THC", p]))
          for c in cfg["classical"] for p in RATES]
    save_csv("breakeven.csv", be)

    fig, ax = plt.subplots(figsize=(9, 5.2)); y, ticks = 0, []
    for c in cfg["classical"]:
        for k, p in enumerate(RATES):
            r = next(b for b in be if b["classical"] == c["label"] and b["system"] == c["system"] and b["error_rate"] == p)
            ax.plot([r["low_mw"], r["high_mw"]], [y + k * .24] * 2, color=SEQ[p], lw=6, solid_capstyle="round",
                    label=f"{RATES[p]} qubit error" if not ticks else None)
        ticks.append((y + .24, f"{c['system']}: {c['label']}")); y += 1.15
    ax.axvspan(OPT[0] * 1e3, OPT[1] * 1e3, color=INK2, alpha=.10, lw=0)
    ax.text((OPT[0] * OPT[1]) ** .5 * 1e3, -.42, f"Optimised design\n{OPT[0]*1e3:g} to {OPT[1]*1e3:g} mW", ha="center", va="bottom", fontsize=9, color=INK2)
    ax.axvline(MID[0] * 1e3, color=INK2, lw=1.5, ls=(0, (4, 2.7)))
    ax.text(MID[0] * 1e3 * .85, -.42, "Other estimate\n6 W", ha="right", va="bottom", fontsize=9, color=INK2)
    ax.set_xscale("log"); ax.set_yticks([t[0] for t in ticks], [t[1] for t in ticks], color=INK); ax.set_ylim(y - .35, -1.1)
    ax.grid(axis="y", visible=False); ax.tick_params(length=0)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v/1e6:g} kW" if v >= 1e6 else f"{v/1e3:g} W" if v >= 1e3 else f"{v:g} mW"))
    ax.set_xlabel("Break-even power per physical qubit (log scale)")
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(.35, -.13), ncol=3)
    finish(fig, ax, "breakeven-power.png", "The power target depends heavily on the classical method",
           "A quantum computer saves energy only if it runs below the bar. Preliminary; BLISS-THC algorithm, one run.")

    # Energy per answer
    items = []
    for s in ("P450", "FeMoco"):
        items += [(s, c["label"], *kwh[c["id"]], BLUE) for c in cfg["classical"] if c["system"] == s]
        m = get[s, "BLISS-THC", 1e-3]
        items += [(s, "Quantum, optimised design", model.quantum_kwh(m, OPT[0]), model.quantum_kwh(m, OPT[1]), ORANGE),
                  (s, "Quantum, 6 to 12 W per qubit", model.quantum_kwh(m, MID[0]), model.quantum_kwh(m, HIGH[0]), ORANGE)]
    fig, ax = plt.subplots(figsize=(9, 4.9)); y, ticks = 0, []
    for i, (s, lab, lo, hi, col) in enumerate(items):
        y += 1.0 if i and items[i - 1][0] == s else 1.6
        if hi / lo < 1.05: ax.plot([lo], [y], "o", ms=9, color=col)
        else: ax.plot([lo, hi], [y, y], color=col, lw=8, solid_capstyle="round")
        ticks.append((y, f"{s}: {lab}"))
    ax.plot([], [], color=BLUE, lw=8, label="Classical"); ax.plot([], [], color=ORANGE, lw=8, label="Quantum (projected)")
    ax.set_xscale("log"); ax.set_yticks([t[0] for t in ticks], [t[1] for t in ticks], color=INK); ax.set_ylim(y + .7, .9)
    ax.grid(axis="y", visible=False); ax.tick_params(length=0)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v/1e6:g} GWh" if v >= 1e6 else f"{v/1e3:g} MWh" if v >= 1e3 else f"{v:g} kWh"))
    ax.set_xlabel("Energy per answer (log scale)"); ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(.35, -.13), ncol=2)
    finish(fig, ax, "energy-per-answer.png", "Which side uses less energy is not settled",
           "Preliminary. Quantum at 0.1% qubit error with BLISS-THC. Classical runs differ in accuracy.")

    # P450 size ladder
    oxo = {k[1]: r for k, r in p450.cheapest(p450.load_rows()).items() if k[0] == "oxo"}
    mean_w = (WPC[0] * WPC[1]) ** .5; lad = []
    for sp, sec in cfg["p450_ladder_cpu_seconds"]["values"].items():
        r = oxo[sp]
        for p in RATES:
            m = model.surface_code(r.toffoli, r.logical_qubits, p)
            lad.append(dict(space=sp, orbitals=r.n_orb, error_rate=p, toffoli=r.toffoli, physical_qubits=m.physical_qubits,
                            hours=round(m.hours, 2), breakeven_mw=model.breakeven_mw_per_qubit(sec / 3600 * mean_w / 1e3, m)))
    save_csv("p450_ladder.csv", lad)
    fig, ax = plt.subplots(figsize=(8, 4.6))
    for p in RATES:
        z = [q for q in lad if q["error_rate"] == p]
        ax.plot([q["orbitals"] for q in z], [q["breakeven_mw"] for q in z], color=SEQ[p], lw=2, marker="o", ms=8, mec="white", mew=1.5)
        ax.text(z[-1]["orbitals"] + 1, z[-1]["breakeven_mw"], RATES[p] + " error", va="center", color=INK, fontsize=9.5)
    ax.set_yscale("log"); ax.set_xlim(12, 66); ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}")); ax.tick_params(length=0)
    ax.set_xlabel("P450 active-space size (orbitals)"); ax.set_ylabel("Break-even power, mW per physical qubit")
    finish(fig, ax, "p450-size.png", "How the P450 power target changes with problem size",
           "Preliminary. Selected-CI runs, not all converged, so targets are likely too low. THC algorithm.")

    # Sensitivity of log10(R) for P450
    pw = [m for m in (get["P450", a, p] for a in ("THC", "BLISS-THC") for p in RATES)]
    names = {"qubit_w": "Power per qubit", "core_h": "Classical core-hours", "wpc": "Watts per core", "runs": "Repeated quantum runs", "alg": "Quantum algorithm", "err": "Qubit error rate"}
    bounds = [[np.log10(OPT[0]), np.log10(HIGH[0])], [np.log10(4570), np.log10(71138)], [np.log10(WPC[0]), np.log10(WPC[1])], [0, np.log10(5)], [0, 2], [0, 3]]
    sp = ProblemSpec({"names": list(names), "bounds": bounds}); sp.sample_sobol(4096, seed=42)
    X = sp.samples; vol = np.log10([m.physical_qubits * m.hours for m in pw])
    idx = np.minimum(X[:, 4].astype(int), 1) * 3 + np.minimum(X[:, 5].astype(int), 2)
    logR = X[:, 0] + vol[idx] + X[:, 3] - X[:, 1] - X[:, 2]
    sp.set_results(logR); sp.analyze_sobol(seed=42)
    st = sorted(zip(names.values(), sp.analysis["ST"]), key=lambda t: t[1])
    save_csv("sensitivity_p450.csv", [dict(input=n, total_index=round(float(v), 4)) for n, v in reversed(st)])
    fig, ax = plt.subplots(figsize=(8, 3.6))
    ax.barh([n for n, _ in st], [v for _, v in st], color=BLUE, height=.5)
    for i, (_, v) in enumerate(st): ax.text(v + .012, i, f"{v:.0%}" if v >= .01 else "<1%", va="center", color=INK)
    ax.set_xlim(0, 1); ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0%}")); ax.grid(axis="y", visible=False)
    ax.tick_params(length=0); ax.tick_params(axis="y", colors=INK); ax.set_xlabel("Share of variation in the result (total Sobol index)")
    finish(fig, ax, "sensitivity.png", "Power per qubit decides the P450 answer", "Preliminary. Ranges as in configs/inputs.yaml; one to five repeated runs.")

    # Summary page
    f = lambda v: num(float(f"{v:.2g}"))
    t1 = [{"System": b["system"], "Classical method": b["classical"], "Convergence": b["convergence"], "Break-even, mW per qubit": rng(float(f"{b['low_mw']:.2g}"), float(f"{b['high_mw']:.2g}"))}
          for b in be if b["error_rate"] == 1e-3]
    t2 = [{"System": s, "Method": lab, "Energy, kWh": f"{f(lo)} to {f(hi)}", "Clean grid, kg CO2e": f"{f(model.carbon_kg(lo, G_LO))} to {f(model.carbon_kg(hi, G_LO))}",
           "Dirty grid, kg CO2e": f"{f(model.carbon_kg(lo, G_HI))} to {f(model.carbon_kg(hi, G_HI))}"} for s, lab, lo, hi, _ in items]
    t3 = [{"System": x["system"], "Algorithm": x["method"], "Qubit error": RATES[x["error_rate"]], "Physical qubits, millions": f"{x['m'].physical_qubits/1e6:.2f}", "Hours": f"{x['m'].hours:.1f}"} for x in machines]
    Path("docs/results.md").write_text(f"""# Stage 1 results (preliminary)

Generated by `scripts/run_stage1.py` from `configs/inputs.yaml`. Do not edit by hand. **Not citable:** some inputs are still secondary or stand-ins; see [Data and evidence](data.md). For what these numbers mean, see [Discussion](discussion.md).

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

## What drives the P450 answer

![Sensitivity ranking for P450](images/sensitivity.png)

## Quantum machines used

All on one surface-code model: 1 microsecond cycle, four magic-state factories, 10% failure budget.

{table(t3, list(t3[0]))}
""")
    print("share of P450 samples where quantum wins:", round(float((logR < 0).mean()), 3))
    for r in t1 + t2: print(*r.values(), sep=" | ")
    for r in lad: print(r["space"], r["orbitals"], r["error_rate"], round(r["breakeven_mw"], 3))
    print([(n, round(float(v), 3)) for n, v in st])


if __name__ == "__main__":
    main()
