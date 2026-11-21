"""Generate all figures for the Physical AI study (PNG 300 dpi + SVG).
Palette: Okabe-Ito (colour-blind safe); hatching keeps boxes distinguishable in grayscale.
Run: python figures/src/make_figures.py"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "svg.fonttype": "none"})
C = {"blue": "#0072B2", "orange": "#E69F00", "green": "#009E73", "sky": "#56B4E9",
     "red": "#D55E00", "purple": "#CC79A7", "yellow": "#F0E442", "grey": "#BBBBBB"}
HATCH = {"blue": "", "orange": "//", "green": "..", "sky": "\\\\", "red": "xx", "purple": "++", "yellow": "--", "grey": ""}


def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".png"), dpi=300, bbox_inches="tight")
    fig.savefig(os.path.join(OUT, name + ".svg"), bbox_inches="tight")
    plt.close(fig)


def box(ax, x, y, w, h, text, color="sky", fs=8.5, alpha=0.35):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                       fc=C[color], ec="black", lw=0.9, alpha=alpha, hatch=HATCH[color])
    ax.add_patch(p)
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc="none", ec="black", lw=0.9))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, wrap=True)


def arrow(ax, x1, y1, x2, y2, style="-|>", ls="-", text=None, rad=0.0, fs=7.5):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=12, lw=1.0,
                        ls=ls, color="black", connectionstyle=f"arc3,rad={rad}")
    ax.add_patch(a)
    if text:
        ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.12, text, ha="center", fontsize=fs, style="italic")


def canvas(w, h, xl, yl):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, xl); ax.set_ylim(0, yl); ax.axis("off")
    return fig, ax


def timeline():
    ev = [(1948, "Wiener: Cybernetics"), (1960, "Kalman filter"), (1961, "Unimate at GM [VERIFY]"),
          (1966, "Shakey (SRI)"), (1988, "ALVINN"), (1991, "Brooks: intelligence\nwithout representation"),
          (1998, "POMDPs for AI"), (2005, "Probabilistic Robotics"), (2012, "MuJoCo"),
          (2017, "Domain randomization"), (2018, "World Models"), (2019, "Dreamer"),
          (2022, "SayCan, RT-1"), (2023, "RT-2, Open X-Embodiment"), (2024, "OpenVLA, Octo, \u03c00"),
          (2025, "Cosmos, GR00T N1,\nGemini Robotics, \u03c00.5")]
    fig, ax = plt.subplots(figsize=(10, 3.4))
    ax.axhline(0, color="black", lw=1)
    for i, (y, t) in enumerate(ev):
        up = 1 if i % 2 == 0 else -1
        lvl = up * (0.9 + 0.6 * ((i // 2) % 2))
        ax.plot([y, y], [0, lvl * 0.85], color=C["blue"], lw=0.8)
        ax.plot(y, 0, "o", color=C["orange"], ms=4, mec="black", mew=0.5)
        ax.text(y, lvl, f"{y}\n{t}", ha="center", va="bottom" if up > 0 else "top", fontsize=7)
    ax.set_xlim(1943, 2030); ax.set_ylim(-2.6, 2.6); ax.axis("off")
    save(fig, "fig2_1_timeline")


def landscape():
    fig, ax = plt.subplots(figsize=(8, 4.2))
    rows = ["Perception", "Prediction /\nworld model", "Decision /\npolicy", "Actuation"]
    cols = ["Embedded\ncontroller", "Cobot /\narm", "AMR /\nforklift", "Drone", "Humanoid", "Autonomous\nvehicle", "Smart\nenvironment"]
    # 2 = central capability, 1 = present, 0 = minor (author's qualitative assessment)
    M = [[1, 2, 2, 2, 2, 2, 2], [1, 1, 1, 1, 2, 2, 2], [2, 2, 2, 1, 2, 2, 2], [2, 2, 1, 1, 2, 2, 1]]
    cmap = matplotlib.colors.ListedColormap(["#F2F2F2", C["sky"], C["blue"]])
    ax.imshow(M, cmap=cmap, vmin=0, vmax=2, aspect="auto")
    for i in range(4):
        for j in range(7):
            ax.text(j, i, ["minor", "present", "central"][M[i][j]], ha="center", va="center", fontsize=7,
                    color="white" if M[i][j] == 2 else "black")
    ax.set_xticks(range(7)); ax.set_xticklabels(cols, fontsize=7.5)
    ax.set_yticks(range(4)); ax.set_yticklabels(rows, fontsize=8)
    ax.tick_params(length=0)
    for s in ax.spines.values(): s.set_visible(False)
    save(fig, "fig2_2_landscape")


def loop():
    fig, ax = canvas(9, 4.2, 10, 5)
    st = [(0.3, "Sense\n$o_t \\sim Z(\\cdot|s_t)$\n$b_t$ update", "sky"),
          (2.3, "Predict\n$p(s_{t+1:t+N}|b_t,a)$", "green"),
          (4.3, "Decide\n$a_t\\sim\\pi_\\theta(\\cdot|b_t,\\ell)$\ns.t. $E[c_i]\\leq d_i$", "orange"),
          (6.3, "Act\nactuators", "red")]
    for x, t, c in st:
        box(ax, x, 2.6, 1.7, 1.2, t, c)
    for i in range(3):
        arrow(ax, st[i][0] + 1.7, 3.2, st[i + 1][0], 3.2)
    box(ax, 8.3, 2.6, 1.5, 1.2, "Environment\n$s_{t+1}\\sim P(\\cdot|s_t,a_t)$", "grey", alpha=0.5)
    arrow(ax, 8.0, 3.2, 8.3, 3.2)
    arrow(ax, 9.05, 2.6, 1.15, 2.6, rad=-0.25, text="")
    ax.text(5.0, 1.15, "physical world closes the loop: delay $d_s$ (sensing)", ha="center", fontsize=7.5, style="italic")
    ax.text(3.3, 4.0, "$d_c$ (compute)", ha="center", fontsize=7.5, style="italic")
    ax.text(7.2, 4.0, "$d_a$ (actuation)", ha="center", fontsize=7.5, style="italic")
    box(ax, 3.3, 0.05, 3.2, 0.8, "Learn (offline, gated release)\n$\\theta \\leftarrow \\theta+\\alpha\\widehat{\\nabla_\\theta J}$ on logs $\\mathcal{D}$", "purple")
    arrow(ax, 1.15, 2.6, 3.3, 0.45, ls="--", rad=0.2)
    arrow(ax, 6.5, 0.45, 5.15, 2.6, ls="--", rad=0.3)
    ax.text(0.2, 4.7, "Online path at rate $f=1/\\Delta t$ (solid); learning path (dashed)", fontsize=8)
    save(fig, "fig2_3_loop")


def fusion():
    fig, ax = canvas(10, 3.6, 12, 4.4)
    sensors = [("Cameras", "sky"), ("LiDAR / depth", "sky"), ("Radar / mmWave", "sky"), ("IMU / encoders", "sky"), ("IoT / RFID / UWB", "sky")]
    for i, (s, c) in enumerate(sensors):
        box(ax, 0.1, 3.6 - i * 0.85, 1.8, 0.65, s, c, fs=7.5)
        arrow(ax, 1.9, 3.92 - i * 0.85, 2.4, 2.2)
    box(ax, 2.4, 1.6, 1.8, 1.2, "Time sync +\ncalibration\n(extrinsics $^A\\mathbf{T}_B$)", "yellow", fs=7.5)
    arrow(ax, 4.2, 2.2, 4.6, 2.2)
    box(ax, 4.6, 2.5, 2.0, 0.9, "Early fusion\n(raw / points)", "green", fs=7.5)
    box(ax, 4.6, 1.5, 2.0, 0.9, "Mid fusion\n(features, BEV)", "green", fs=7.5)
    box(ax, 4.6, 0.5, 2.0, 0.9, "Late fusion\n(detections, tracks)", "green", fs=7.5)
    for y in (2.95, 1.95, 0.95):
        arrow(ax, 6.6, y, 7.1, 2.0)
    box(ax, 7.1, 1.4, 2.2, 1.2, "State estimation\n(KF / EKF / UKF / PF)\n$\\mathbf{x}_t,\\mathbf{P}_t$", "orange", fs=7.5)
    arrow(ax, 9.3, 2.0, 9.7, 2.0)
    box(ax, 9.7, 1.4, 2.2, 1.2, "World state\nobjects, tracks, BEV /\noccupancy + uncertainty", "blue", fs=7.5)
    save(fig, "fig3_1_fusion")


def world_model():
    fig, ax = canvas(9.5, 3.8, 11, 4.4)
    box(ax, 0.1, 2.8, 1.6, 1.0, "Observation\n$o_t$ (images,\nproprio)", "grey", alpha=0.5)
    box(ax, 2.2, 2.8, 1.8, 1.0, "Encoder\n$q_\\phi(z_t|h_t,o_t)$", "sky")
    box(ax, 4.6, 2.8, 2.2, 1.0, "Latent dynamics\n$h_t=f(h_{t-1},z_{t-1},a_{t-1})$\n$p_\\theta(\\hat z_t|h_t)$", "green", fs=7.5)
    box(ax, 7.4, 3.3, 1.9, 0.8, "Decoder\n$p_\\theta(o_t|h_t,z_t)$", "orange", fs=7.5)
    box(ax, 7.4, 2.3, 1.9, 0.8, "Reward head\n$p_\\theta(r_t|h_t,z_t)$", "orange", fs=7.5)
    box(ax, 4.6, 0.4, 2.2, 1.1, "Planner / actor\n(imagined rollouts,\nMPC or $\\pi$ in latent space)", "purple", fs=7.5)
    box(ax, 9.7, 0.4, 1.2, 1.1, "Action\n$a_t$", "red")
    arrow(ax, 1.7, 3.3, 2.2, 3.3); arrow(ax, 4.0, 3.3, 4.6, 3.3)
    arrow(ax, 6.8, 3.5, 7.4, 3.7); arrow(ax, 6.8, 3.1, 7.4, 2.7)
    arrow(ax, 5.7, 2.8, 5.7, 1.5, style="<|-|>", text="imagine $\\hat z_{t+1:t+N}$")
    arrow(ax, 6.8, 0.95, 9.7, 0.95)
    arrow(ax, 10.3, 1.5, 6.2, 2.8, ls="--", rad=0.3)
    save(fig, "fig4_1_world_model")


def vla():
    fig, axs = plt.subplots(1, 2, figsize=(10, 4))
    for ax, title, head, col in [(axs[0], "(a) Token-based action head", "LLM backbone\nautoregressive\naction tokens\n(binning or FAST)", "orange"),
                                 (axs[1], "(b) Diffusion / flow action head", "VLM backbone\n+ action expert\n(denoise / integrate\n$v_\\theta$ over $\\tau$)", "green")]:
        ax.set_xlim(0, 6); ax.set_ylim(0, 6); ax.axis("off"); ax.set_title(title, fontsize=9)
        box(ax, 0.1, 4.3, 1.7, 0.9, "Images", "sky"); box(ax, 0.1, 3.1, 1.7, 0.9, "Instruction $\\ell$", "sky")
        box(ax, 0.1, 1.9, 1.7, 0.9, "Proprio state", "sky")
        box(ax, 2.3, 4.3, 1.6, 0.9, "Vision enc.\n(SigLIP, DINOv2)", "yellow", fs=7.5)
        box(ax, 2.3, 1.6, 1.8, 2.4, head, col, fs=7.5)
        box(ax, 4.5, 2.2, 1.4, 1.2, "Detokenize /\naction chunk\n$\\mathbf{A}_t$", "red", fs=7.5)
        arrow(ax, 1.8, 4.75, 2.3, 4.75); arrow(ax, 3.1, 4.3, 3.1, 4.0)
        arrow(ax, 1.8, 3.55, 2.3, 3.3); arrow(ax, 1.8, 2.35, 2.3, 2.4)
        arrow(ax, 4.1, 2.8, 4.5, 2.8)
        ax.text(3.0, 0.8, "e.g. RT-2, OpenVLA" if col == "orange" else "e.g. \u03c00, GR00T N1, Octo", ha="center", fontsize=8, style="italic")
    save(fig, "fig5_1_vla")


def datasets_chart():
    names = ["DROID [76k]", "Octo training mix\n(OXE subset) [800k]", "OpenVLA training\n[970k]"]
    vals = [76_000, 800_000, 970_000]
    fig, ax = plt.subplots(figsize=(6.5, 2.8))
    bars = ax.barh(names, vals, color=[C["sky"], C["orange"], C["blue"]], edgecolor="black", hatch="//")
    bars[0].set_hatch(""); bars[2].set_hatch("..")
    ax.set_xscale("log"); ax.set_xlabel("Robot trajectories / demonstrations (log scale)")
    for b, v in zip(bars, vals):
        ax.text(v * 1.1, b.get_y() + b.get_height() / 2, f"{v:,}", va="center", fontsize=8)
    ax.set_xlim(1e4, 5e6)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "fig5_2_datasets")


def libero_chart():
    fig, ax = plt.subplots(figsize=(5, 2.8))
    names = ["OpenVLA\n(fine-tuned)", "OpenVLA-OFT"]
    vals = [76.5, 97.1]
    bars = ax.bar(names, vals, color=[C["grey"], C["green"]], edgecolor="black")
    bars[1].set_hatch("..")
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 1, f"{v}%", ha="center", fontsize=9)
    ax.set_ylim(0, 110); ax.set_ylabel("Avg. success rate, 4 LIBERO suites (%)")
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "fig5_3_libero")


def sim2real():
    fig, ax = canvas(10, 3.4, 12, 4)
    box(ax, 0.1, 1.5, 1.9, 1.2, "Randomization\ndistribution $\\Xi$\n(textures, light,\nmass, friction,\nlatency, noise)", "yellow", fs=7)
    box(ax, 2.6, 1.5, 1.9, 1.2, "Simulator\n$P_\\mu$, $\\mu\\sim\\Xi$\n(N parallel envs)", "sky", fs=7.5)
    box(ax, 5.1, 1.5, 1.9, 1.2, "Train policy /\nperception\n$\\max_\\theta E_{\\mu}[J_\\mu(\\pi_\\theta)]$", "orange", fs=7.5)
    box(ax, 7.6, 1.5, 1.9, 1.2, "Sim evaluation\n+ held-out $\\mu$\n(stress tests)", "green", fs=7.5)
    box(ax, 10.1, 1.5, 1.8, 1.2, "Staged real\ndeployment\n(shadow \u2192 limited)", "red", fs=7.5)
    for x in (2.0, 4.5, 7.0, 9.5):
        arrow(ax, x, 2.1, x + 0.6, 2.1)
    box(ax, 4.0, 0.0, 4.2, 0.8, "System identification / real-to-sim: update nominal $\\mu$ and $\\Xi$ from real logs", "purple", fs=7.5)
    arrow(ax, 11.0, 1.5, 8.2, 0.4, ls="--", rad=-0.2)
    arrow(ax, 4.0, 0.4, 1.05, 1.5, ls="--", rad=-0.2)
    save(fig, "fig8_1_sim2real")


def twin():
    fig, ax = canvas(10, 4, 12, 5)
    box(ax, 0.1, 3.4, 2.0, 1.1, "Physical asset\n(sensors, PLCs,\nrobots, people)", "grey", alpha=0.5)
    box(ax, 2.7, 3.4, 2.1, 1.1, "Ingestion\nOPC UA / MQTT /\nROS 2 bridges", "sky", fs=7.5)
    box(ax, 5.4, 3.4, 2.1, 1.1, "Event log /\nstreaming\n(time-stamped)", "yellow", fs=7.5)
    box(ax, 8.1, 3.4, 3.7, 1.1, "State sync\n(estimator; bounded staleness $\\delta$)", "orange", fs=7.5)
    box(ax, 8.1, 1.7, 3.7, 1.2, "Digital twin\nscene (OpenUSD) + models\n(physics, process, ML)", "blue", fs=7.5)
    box(ax, 4.6, 1.7, 2.9, 1.2, "What-if / co-simulation\n(FMI) / optimization", "green", fs=7.5)
    box(ax, 0.1, 1.7, 3.9, 1.2, "Decision + governance\n(human approval / automatic\nwithin guardrails)", "purple", fs=7.5)
    box(ax, 0.1, 0.1, 3.9, 0.9, "Actuation: commands to assets,\nwork orders, notifications", "red", fs=7.5)
    arrow(ax, 2.1, 3.95, 2.7, 3.95); arrow(ax, 4.8, 3.95, 5.4, 3.95); arrow(ax, 7.5, 3.95, 8.1, 3.95)
    arrow(ax, 9.95, 3.4, 9.95, 2.9); arrow(ax, 8.1, 2.3, 7.5, 2.3); arrow(ax, 4.6, 2.3, 4.0, 2.3)
    arrow(ax, 2.05, 1.7, 2.05, 1.0); arrow(ax, 1.0, 1.0, 1.0, 3.4, ls="--", rad=0.0)
    save(fig, "fig8_2_twin")


def architecture():
    fig, ax = canvas(9, 6.5, 10, 9)
    layers = [("Human interface: dashboards, alerts, natural-language agents, approvals", "purple"),
              ("Actuation layer: robots, AMR fleets, building systems, work orders, notifications", "red"),
              ("Reasoning layer: world model, VLM/LLM agents, optimizers, schedulers, policies", "orange"),
              ("Digital twin: spatial model (OpenUSD), process state, simulation, what-if", "blue"),
              ("Data / streaming layer: event log, time-series, spatial store, data contracts", "yellow"),
              ("Edge layer: GPU/CPU gateways, perception inference, local safety loops", "green"),
              ("Sensing layer: cameras, LiDAR, RFID/UWB, IoT, PLCs, robot telemetry", "sky")]
    for i, (t, c) in enumerate(layers):
        box(ax, 0.2, 7.7 - i * 1.1, 7.6, 0.9, t, c, fs=8)
    box(ax, 8.1, 0.0, 1.8, 8.6, "Governance\nlayer\n\nguardrails\n\nevidence\ngates\n\nescalation\n\naudit log\n\nstop &\nroll back\n\nsecurity\n(IEC 62443)\n\nprivacy\n(LGPD)", "grey", fs=7.5, alpha=0.5)
    arrow(ax, 7.4, 0.95, 7.4, 6.6, text="")
    ax.text(7.55, 3.8, "data up", rotation=90, fontsize=7, style="italic")
    arrow(ax, 0.6, 6.6, 0.6, 2.0)
    ax.text(0.25, 4.3, "commands down", rotation=90, fontsize=7, style="italic")
    save(fig, "fig9_1_architecture")


def governance():
    fig, ax = canvas(10, 3.6, 12, 4.2)
    modes = [("1. Human pre-validation\nhumans set and validate\nguardrails; evidence\ngates before release", "sky"),
             ("2. Autonomous execution\nAI operates inside\nthe guardrails\n(speed, zones, budgets)", "green"),
             ("3. Escalation\nguardrail violated or\nuncertain case goes\nto the right person", "orange"),
             ("4. Stop & roll back\nsafety, quality or cyber\nrisk: safe state, undo,\ncontain propagation", "red")]
    for i, (t, c) in enumerate(modes):
        box(ax, 0.2 + i * 2.95, 1.3, 2.6, 2.2, t, c, fs=7.2)
        if i < 3:
            arrow(ax, 2.8 + i * 2.95, 2.4, 3.15 + i * 2.95, 2.4)
    ax.text(6.0, 0.6, "Mode 1 sets the rules; modes 2 \u2192 4 increase the severity of intervention (each triggered by explicit, logged conditions)",
            ha="center", fontsize=8, style="italic")
    save(fig, "fig10_1_governance")


if __name__ == "__main__":
    import sys
    selected = sys.argv[1:]
    for f in (timeline, landscape, loop, fusion, world_model, vla, datasets_chart, libero_chart,
              sim2real, twin, architecture, governance):
        if not selected or f.__name__ in selected:
            f()
    print("figures:", sorted(os.listdir(OUT)))
