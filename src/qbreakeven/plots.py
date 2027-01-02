"""Draw the results figures. Each function takes rows from analysis.py and returns a figure; no calculation happens here."""
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
BLUE, ORANGE = "#257de0", "#f47230"
SEQ = {1e-3: "#84b9f3", 1e-4: "#257de0", 1e-5: "#0f4a96"}
RATES = {1e-3: "0.1%", 1e-4: "0.01%", 1e-5: "0.001%"}
STYLE = {"font.size": 10, "text.color": INK, "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
         "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True}


def start(size):
    plt.rcParams.update(STYLE)
    return plt.subplots(figsize=size)


def finish(fig, title, sub):
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.62 / fig.get_figheight()))
    fig.text(0.015, 1 - 0.10 / fig.get_figheight(), title, fontsize=13, weight="bold", va="top")
    fig.text(0.015, 1 - 0.37 / fig.get_figheight(), sub, fontsize=9.5, color=INK2, va="top")
    return fig


def breakeven(rows, power):
    """Bars: break-even range per classical method. Shading: published hardware power."""
    fig, ax = start((9, 5.2)); y, ticks = 0, []
    opt, mid = power["optimised"], power["rand"][0]
    for system, method in dict.fromkeys((r["system"], r["classical"]) for r in rows):
        for k, p in enumerate(RATES):
            r = next(r for r in rows if (r["system"], r["classical"], r["error_rate"]) == (system, method, p))
            ax.plot([r["low_mw"], r["high_mw"]], [y + k * .24] * 2, color=SEQ[p], lw=6, solid_capstyle="round",
                    label=f"{RATES[p]} qubit error" if not ticks else None)
        ticks.append((y + .24, f"{system}: {method}")); y += 1.15
    ax.axvspan(opt[0] * 1e3, opt[1] * 1e3, color=INK2, alpha=.10, lw=0)
    ax.text((opt[0] * opt[1]) ** .5 * 1e3, -.42, f"Optimised design\n{opt[0]*1e3:g} to {opt[1]*1e3:g} mW", ha="center", va="bottom", fontsize=9, color=INK2)
    ax.axvline(mid * 1e3, color=INK2, lw=1.5, ls=(0, (4, 2.7)))
    ax.text(mid * 1e3 * .85, -.42, f"Other estimate\n{mid:g} W", ha="right", va="bottom", fontsize=9, color=INK2)
    ax.set_xscale("log"); ax.set_yticks([t[0] for t in ticks], [t[1] for t in ticks], color=INK); ax.set_ylim(y - .35, -1.1)
    ax.grid(axis="y", visible=False); ax.tick_params(length=0)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v/1e6:g} kW" if v >= 1e6 else f"{v/1e3:g} W" if v >= 1e3 else f"{v:g} mW"))
    ax.set_xlabel("Break-even power per physical qubit (log scale)")
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(.35, -.13), ncol=3)
    return finish(fig, "The power target depends heavily on the classical method",
                  "A quantum computer saves energy only if it runs below the bar. Preliminary; BLISS-THC algorithm, one run.")


def energy(rows):
    fig, ax = start((9, 4.9)); y, ticks = 0, []
    for i, r in enumerate(rows):
        lo, hi, col = r["low_kwh"], r["high_kwh"], BLUE if r["side"] == "classical" else ORANGE
        y += 1.0 if i and rows[i - 1]["system"] == r["system"] else 1.6
        if hi / lo < 1.05: ax.plot([lo], [y], "o", ms=9, color=col)
        else: ax.plot([lo, hi], [y, y], color=col, lw=8, solid_capstyle="round")
        ticks.append((y, f"{r['system']}: {r['method']}"))
    ax.plot([], [], color=BLUE, lw=8, label="Classical"); ax.plot([], [], color=ORANGE, lw=8, label="Quantum (projected)")
    ax.set_xscale("log"); ax.set_yticks([t[0] for t in ticks], [t[1] for t in ticks], color=INK); ax.set_ylim(y + .7, .9)
    ax.grid(axis="y", visible=False); ax.tick_params(length=0)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v/1e6:g} GWh" if v >= 1e6 else f"{v/1e3:g} MWh" if v >= 1e3 else f"{v:g} kWh"))
    ax.set_xlabel("Energy per answer (log scale)"); ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(.35, -.13), ncol=2)
    return finish(fig, "Which side uses less energy is not settled",
                  "Preliminary. Quantum at 0.1% qubit error with BLISS-THC. Classical runs differ in accuracy.")


def ladder(rows):
    fig, ax = start((8, 4.6))
    for p in RATES:
        z = [r for r in rows if r["error_rate"] == p]
        ax.plot([r["orbitals"] for r in z], [r["breakeven_mw"] for r in z], color=SEQ[p], lw=2, marker="o", ms=8, mec="white", mew=1.5)
        ax.text(z[-1]["orbitals"] + 1, z[-1]["breakeven_mw"], RATES[p] + " error", va="center", color=INK, fontsize=9.5)
    ax.set_yscale("log"); ax.set_xlim(12, 66); ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}")); ax.tick_params(length=0)
    ax.set_xlabel("P450 active-space size (orbitals)"); ax.set_ylabel("Break-even power, mW per physical qubit")
    return finish(fig, "How the P450 power target changes with problem size",
                  "Preliminary. Selected-CI runs, not all converged, so targets are likely too low. THC algorithm.")


METHOD_STYLE = [(BLUE, "-"), (ORANGE, (0, (5, 2))), ("#14866d", (0, (1.5, 1.5)))]


def watts(v, _=None):
    return f"{v/1e3:g} W" if v >= 1e3 else f"{v:g} mW"


def advantage(rows, system, hardware):
    """Chance of quantum advantage against hardware power. Columns: qubit error rate. Rows: algorithm."""
    rows = [r for r in rows if r["system"] == system]
    unique = lambda k: list(dict.fromkeys(r[k] for r in rows))
    methods, algorithms, rates = unique("classical"), unique("algorithm"), unique("error_rate")
    plt.rcParams.update(STYLE)
    fig, axes = plt.subplots(2, 2, figsize=(10, 7), sharex=True, sharey=True)
    for i, a in enumerate(algorithms):
        for j, p in enumerate(rates):
            ax = axes[i, j]
            for h in hardware:
                ax.axvspan(*h["mw"], color=INK2, alpha=.13, lw=0)
                if i == 0: ax.text((h["mw"][0] * h["mw"][1]) ** .5, 1.03, h["label"].replace(" ", "\n", 1), ha="center", va="bottom", fontsize=8, color=INK2)
            for m, (col, ls) in zip(methods, METHOD_STYLE):
                z = [r for r in rows if (r["classical"], r["algorithm"], r["error_rate"]) == (m, a, p)]
                ax.plot([r["power_mw"] for r in z], [r["chance"] for r in z], color=col, ls=ls, lw=2.2, label=m)
            ax.set_xscale("log"); ax.set_xlim(.3, 3e4); ax.set_ylim(0, 1.01); ax.tick_params(length=0, which="both")
            ax.xaxis.set_major_formatter(FuncFormatter(watts)); ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0%}"))
            ax.text(.985, .95, f"{a}\n{RATES[p]} qubit error", transform=ax.transAxes, ha="right", va="top", fontsize=9, weight="bold",
                    bbox=dict(fc="white", ec="none", alpha=.85, pad=2))
            if i == 1: ax.set_xlabel("Hardware power per physical qubit (log scale)")
            if j == 0: ax.set_ylabel("Samples where quantum\nuses less energy")
    fig.legend(*axes[0, 0].get_legend_handles_labels(), loc="lower center", ncol=3, frameon=False)
    fig.tight_layout(rect=(0, .045, 1, .91), h_pad=2)
    fig.text(.015, .985, f"{system}: the chance of quantum advantage falls as hardware power rises", fontsize=13, weight="bold", va="top")
    note = "No state-preparation cost was found, so this flatters quantum." if system == "P450" else "Includes state preparation."
    fig.text(.015, .948, f"100,000 combinations of published ranges, two runs. {note} Not a real-world probability.", fontsize=9.5, color=INK2, va="top")
    return fig


def ranking(rows):
    """What moves the break-even power, for each molecule."""
    plt.rcParams.update(STYLE)
    systems = list(dict.fromkeys(r["system"] for r in rows))
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), sharex=True)
    for ax, s in zip(axes, systems):
        z = [r for r in rows if r["system"] == s][::-1]
        ax.barh([r["input"] for r in z], [r["total_index"] for r in z], color=BLUE, height=.55)
        for i, r in enumerate(z):
            v = r["total_index"]; ax.text(v + .012, i, f"{v:.0%}" if v >= .01 else "<1%", va="center", color=INK)
        ax.set_xlim(0, 1); ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0%}")); ax.grid(axis="y", visible=False)
        ax.tick_params(length=0); ax.tick_params(axis="y", colors=INK); ax.set_title(s, loc="left", fontsize=11, weight="bold")
        ax.set_xlabel("Share of variation (total Sobol index)")
    return finish(fig, "What moves the power target", "Hardware power is not an input here. Algorithms, error rates and classical methods count as equally likely choices.")
