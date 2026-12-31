"""Figures for docs/study, in light and dark versions, from configs/inputs.yaml and the project model.

Two cases are not in the project inputs yet (roadmap T3), so they are defined here with their sources.
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import yaml
from matplotlib.ticker import FuncFormatter, NullFormatter

from qbreakeven import model

OUT = Path("docs/images/study")
THEMES = {"light": dict(ink="#191919", ink2="#666666", grid="#e7e7e7", axis="#c2c2c2", band="#666666", a="#257de0", b="#f47230", bg="#ffffff"),
          "dark": dict(ink="#e8e8e8", ink2="#a8a8a8", grid="#34363c", axis="#55585f", band="#a8a8a8", a="#338ced", b="#e76624", bg="#1e2129")}

cfg = yaml.safe_load(Path("configs/inputs.yaml").read_text())
WPC = tuple(cfg["watts_per_core"]["range"])
KWH = {c["id"]: model.classical_kwh(c, WPC) for c in cfg["classical"]}
QUANTUM = {q["id"]: (q["toffoli"], q["logical_qubits"]) for q in cfg["quantum"]}
# Low et al. 2025, PRX 15, 041016. FeMoco: Table I. P450: our derivation, pi * lambda / (2 * 1 mHa) * block-encoding cost.
QUANTUM["femoco_sa"] = (9.99e8, 1459)
QUANTUM["p450_sa"] = (math.pi * 32.7923 / 2e-3 * 9535, 1150)
# mW per physical qubit. Fellous-Asiani et al. 2023 (first two); Parker and Vermeer 2023, Dallaire-Demers et al. 2026 (last).
POWER = {"Future\ndesign\n1–2 mW": (1, 2), "Current\nelectronics\n15–30 mW": (15, 30), "Scaled\nfrom today\n6–12 W": (6000, 12000)}
GRID = {"Norway": 28.11, "World": 458.29, "South Africa": 699.29}  # Ember via Our World in Data, 2025, g CO2e/kWh
ROWS = [("p450_goings", "p450", "P450, DMRG"), ("p450_koh", "p450", "P450, selected CI"), ("femoco_afqmc", "femoco", "FeMoco, AFQMC"),
        ("femoco_koh", "femoco", "FeMoco, selected CI"), ("femoco_dmrg", "femoco", "FeMoco, DMRG projection")]


def machine(key, error_rate=1e-3):
    return model.surface_code(*QUANTUM[key], error_rate)


def base(t, size):
    plt.rcParams.update({"font.size": 10.5, "text.color": t["ink"], "axes.labelcolor": t["ink2"], "axes.edgecolor": t["axis"], "xtick.color": t["ink2"],
                         "ytick.color": t["ink"], "axes.spines.top": False, "axes.spines.right": False, "svg.hashsalt": "study"})
    fig, ax = plt.subplots(figsize=size)
    ax.tick_params(length=0); ax.grid(axis="x", color=t["grid"], lw=.8); ax.set_axisbelow(True)
    return fig, ax


def save(fig, name, theme):
    fig.savefig(OUT / f"{name}-{theme}.svg", transparent=True, bbox_inches="tight", pad_inches=.05, metadata={"Date": None})
    plt.close(fig)


def bar(ax, lo, hi, y, color):
    ax.plot([lo, hi], [y, y], color=color, lw=7, solid_capstyle="butt")


def breakeven(theme, t):
    fig, ax = base(t, (8, 4.6))
    for label, (lo, hi) in POWER.items():
        ax.axvspan(lo, hi, color=t["band"], alpha=.18, lw=0)
        ax.text((lo * hi) ** .5, -.62, label, ha="center", va="bottom", fontsize=9, color=t["ink2"])
    for i, (cid, system, _) in enumerate(ROWS):
        for dy, alg, c in ((-.15, "bliss", "a"), (.15, "sa", "b")):
            bar(ax, *(model.breakeven_mw_per_qubit(e, machine(f"{system}_{alg}")) for e in KWH[cid]), i + dy, t[c])
    ax.set_xscale("log"); ax.set_xlim(.2, 2e6); ax.set_ylim(4.5, -.55); ax.set_yticks(range(5), [r[2] for r in ROWS])
    ax.set_xticks([10.0 ** k for k in range(7)]); ax.xaxis.set_minor_formatter(NullFormatter()); ax.minorticks_off()
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v/1e6:g} kW" if v >= 1e6 else f"{v/1e3:g} W" if v >= 1e3 else f"{v:g} mW"))
    ax.set_xlabel("Break-even power per physical qubit (log scale)")
    ax.legend([plt.Line2D([], [], color=t[c], lw=7) for c in "ab"], ["BLISS-THC", "DFTHC+SA"], loc="upper center", bbox_to_anchor=(.42, -.14), ncol=2, frameon=False)
    save(fig, "breakeven", theme)


def carbon(theme, t):
    fig, ax = base(t, (8, 3.1))
    q = [model.quantum_kwh(machine("femoco_bliss"), w / 1e3) for w in POWER["Future\ndesign\n1–2 mW"]]
    for i, g in enumerate(GRID.values()):
        for dy, energy, c in ((-.15, KWH["femoco_afqmc"], "a"), (.15, q, "b")):
            lo, hi = (model.carbon_kg(e, g) for e in energy)
            bar(ax, lo, hi, i + dy, t[c])
            ax.text(hi * 1.08, i + dy, f"{float(f'{lo:.2g}'):,g}–{float(f'{hi:.2g}'):,g}", va="center", fontsize=9, color=t["ink2"])
    ax.set_xscale("log"); ax.set_xlim(3, 9000); ax.set_ylim(2.5, -.5); ax.set_yticks(range(3), [f"{k} ({v:.0f} g/kWh)" for k, v in GRID.items()])
    ax.set_xticks([10, 100, 1000]); ax.xaxis.set_minor_formatter(NullFormatter()); ax.minorticks_off()
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.set_xlabel("Operational carbon for one FeMoco answer, kg CO₂e (log scale)")
    ax.legend([plt.Line2D([], [], color=t[c], lw=7) for c in "ab"], ["Classical, AFQMC", "Quantum, 1–2 mW future design"], loc="upper center", bbox_to_anchor=(.42, -.22), ncol=2, frameon=False)
    save(fig, "carbon", theme)


def total_indices(watts):
    """Exact total Sobol indices for log10(E_Q / E_C) of P450; same ranges as run_stage1.py except power per qubit."""
    var = lambda lo, hi: math.log10(hi / lo) ** 2 / 12
    vol = np.array([[math.log10(m.physical_qubits * m.hours) for m in (machine(k, p) for p in (1e-3, 1e-4, 1e-5))] for k in ("p450_thc", "p450_bliss")])
    single = {"Power per qubit": var(*watts), "Classical core-hours": var(4570, 71138), "Repeated quantum runs": var(1, 5), "Watts per core": var(*WPC)}
    total = sum(single.values()) + vol.var()
    single |= {"Qubit error rate": vol.var(axis=1).mean(), "Quantum algorithm": vol.var(axis=0).mean()}
    return {k: v / total for k, v in single.items()}


def sensitivity(theme, t):
    wide, narrow = total_indices((.001, 12)), total_indices((.001, .03))
    names = sorted(wide, key=wide.get, reverse=True)
    fig, ax = base(t, (8, 4))
    for i, n in enumerate(names):
        for dy, v, c in ((-.18, wide[n], "a"), (.18, narrow[n], "b")):
            ax.barh(i + dy, v, height=.3, color=t[c])
            ax.text(v + .01, i + dy, f"{v:.2f}" if v >= .01 else "<0.01", va="center", fontsize=9, color=t["ink2"])
    ax.set_yticks(range(6), names); ax.set_ylim(5.5, -.5); ax.set_xlim(0, .8); ax.set_xlabel("Total Sobol index")
    ax.legend([plt.Rectangle((0, 0), 1, 1, color=t[c]) for c in "ab"], ["Power varied 1 mW to 12 W (report)", "Power varied 1 to 30 mW (extra check)"], loc="upper center", bbox_to_anchor=(.35, -.16), ncol=2, frameon=False)
    save(fig, "sensitivity", theme)
    return wide, narrow


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for theme, t in THEMES.items():
        breakeven(theme, t); carbon(theme, t); s = sensitivity(theme, t)
    for x in s: print({k: round(float(v), 3) for k, v in x.items()})
