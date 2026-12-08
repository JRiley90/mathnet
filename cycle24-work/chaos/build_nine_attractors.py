#!/usr/bin/env python3
"""MATHNET chaos visual — nine strange attractors by exact RK4 integration.

No AI art: every curve is a numerical trajectory of the stated ODE system.
Lorenz Lyapunov spectrum by Benettin QR tangent dynamics; cross-checked by
the two-trajectory renormalisation method and a second step size.
Outputs: nine-attractors.png + results.json (all computed numbers).
"""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
import matplotlib.image as mpimg

OUT = "/home/hatch/workspace/commercial/mathnet/cycle24-work/chaos"
BANZAI = "/home/hatch/workspace/commercial/mathnet/cycle24-work/diagrams/banzai-cutout.png"

BG = "#0a0e1a"; PANEL = "#0d1328"; INK = "#e8ecf4"; MUTED = "#9aa7c2"
CYAN = "#22d3ee"; AMBER = "#f5a623"; GRID = "#26335c"

# ---------------------------------------------------------------- systems
def lorenz(x, s=10.0, r=28.0, b=8/3):
    return np.array([s*(x[1]-x[0]), x[0]*(r-x[2])-x[1], x[0]*x[1]-b*x[2]])
def lorenz_jac(x, s=10.0, r=28.0, b=8/3):
    return np.array([[-s, s, 0.0], [r-x[2], -1.0, -x[0]], [x[1], x[0], -b]])

def chen(x, a=35.0, b=3.0, c=28.0):
    return np.array([a*(x[1]-x[0]), (c-a)*x[0]-x[0]*x[2]+c*x[1], x[0]*x[1]-b*x[2]])
def lu(x, a=36.0, b=3.0, c=20.0):
    return np.array([a*(x[1]-x[0]), -x[0]*x[2]+c*x[1], x[0]*x[1]-b*x[2]])
def rossler(x, a=0.2, b=0.2, c=5.7):
    return np.array([-x[1]-x[2], x[0]+a*x[1], b+x[2]*(x[0]-c)])
def chua(x, al=15.6, be=28.0, m0=-8/7, m1=-5/7):
    f = m1*x[0] + 0.5*(m0-m1)*(abs(x[0]+1)-abs(x[0]-1))
    return np.array([al*(x[1]-x[0]-f), x[0]-x[1]+x[2], -be*x[1]])
def dadras(x, a=3.0, b=2.7, c=1.7, d=2.0, h=9.0):
    return np.array([x[1]-a*x[0]+b*x[1]*x[2], c*x[1]-x[0]*x[2]+x[2], d*x[0]*x[1]-h*x[2]])
def thomas(x, b=0.18):
    return np.array([np.sin(x[1])-b*x[0], np.sin(x[2])-b*x[1], np.sin(x[0])-b*x[2]])
def halvorsen(x, a=1.4):
    return np.array([-a*x[0]-4*x[1]-4*x[2]-x[1]**2,
                     -a*x[1]-4*x[2]-4*x[0]-x[2]**2,
                     -a*x[2]-4*x[0]-4*x[1]-x[0]**2])
def aizawa(x, a=0.95, b=0.7, c=0.6, d=3.5, e=0.25, f=0.1):
    return np.array([(x[2]-b)*x[0]-d*x[1], d*x[0]+(x[2]-b)*x[1],
                     c+a*x[2]-x[2]**3/3-(x[0]**2+x[1]**2)*(1+e*x[2])+f*x[2]*x[0]**3])

# name, year-label, f, x0, dt, transient_time, plot_time, params-label, view(elev,azim)
SYSTEMS = [
    ("Lorenz", "1963", lorenz, [1, 1, 20], 0.005, 20, 55,
     r"$\sigma$=10, $\rho$=28, $\beta$=8/3", (22, -58)),
    ("Chen", "1999", chen, [-10, 0, 37], 0.002, 20, 45,
     "a=35, b=3, c=28", (22, -58)),
    ("Lü", "2002", lu, [1, 1, 20], 0.002, 20, 45,
     "a=36, b=3, c=20", (22, -58)),
    ("Rössler", "1976", rossler, [1, 1, 1], 0.01, 50, 260,
     "a=b=0.2, c=5.7", (28, -55)),
    ("Chua", "1983", chua, [0.1, 0, 0], 0.005, 50, 160,
     r"$\alpha$=15.6, $\beta$=28, $m_0$=-8/7, $m_1$=-5/7", (14, -88)),
    ("Dadras", "2009", dadras, [0.3, 0.3, 0.3], 0.002, 20, 60,
     "a=3, b=2.7, c=1.7, d=2, h=9", (24, -60)),
    ("Thomas", "1999", thomas, [0.1, 0, 0], 0.02, 100, 700,
     "b=0.18", (22, -55)),
    ("Halvorsen", "Sprott 1997", halvorsen, [-5, 0, 0], 0.005, 50, 90,
     "a=1.4", (24, -55)),
    ("Langford (“Aizawa”)", "1984", aizawa, [0.1, 0, 0], 0.01, 50, 220,
     "a=0.95, b=0.7, c=0.6, d=3.5, e=0.25, f=0.1", (18, -60)),
]

def rk4_step(f, x, dt):
    k1 = f(x); k2 = f(x + dt/2*k1); k3 = f(x + dt/2*k2); k4 = f(x + dt*k3)
    return x + dt/6*(k1 + 2*k2 + 2*k3 + k4)

def integrate(f, x0, dt, t_trans, t_plot):
    x = np.array(x0, float)
    for _ in range(int(t_trans/dt)):
        x = rk4_step(f, x, dt)
    n = int(t_plot/dt)
    out = np.empty((n, 3))
    for i in range(n):
        x = rk4_step(f, x, dt)
        out[i] = x
    return out

def twin(f, x0, dt, t_trans, t_plot, d0=1e-8):
    x = np.array(x0, float)
    for _ in range(int(t_trans/dt)):
        x = rk4_step(f, x, dt)
    y = x + np.array([d0, 0.0, 0.0])
    n = int(t_plot/dt)
    A = np.empty((n, 3)); B = np.empty((n, 3))
    for i in range(n):
        x = rk4_step(f, x, dt); y = rk4_step(f, y, dt)
        A[i] = x; B[i] = y
    return A, B

# ---------------------------------------------------------------- Lyapunov
def benettin_qr(dt=0.005, T=3000.0, tau=0.5, transient=100.0):
    x = np.array([1.0, 1.0, 20.0])
    for _ in range(int(transient/dt)):
        x = rk4_step(lorenz, x, dt)
    def aug(y):
        xx = y[:3]; V = y[3:].reshape(3, 3)
        return np.concatenate([lorenz(xx), (lorenz_jac(xx) @ V).ravel()])
    Q = np.eye(3); logs = np.zeros(3)
    nsteps = int(tau/dt); nren = int(T/tau)
    for _ in range(nren):
        y = np.concatenate([x, Q.ravel()])
        for _ in range(nsteps):
            y = rk4_step(aug, y, dt)
        x = y[:3]; V = y[3:].reshape(3, 3)
        Q, R = np.linalg.qr(V)
        logs += np.log(np.abs(np.diag(R)))
    return logs / T

def two_traj(dt=0.005, T=3000.0, tau=1.0, d0=1e-8, transient=100.0):
    x = np.array([1.0, 1.0, 20.0])
    for _ in range(int(transient/dt)):
        x = rk4_step(lorenz, x, dt)
    y = x + np.array([d0, 0.0, 0.0])
    total = 0.0; nsteps = int(tau/dt); nren = int(T/tau)
    for _ in range(nren):
        for _ in range(nsteps):
            x = rk4_step(lorenz, x, dt); y = rk4_step(lorenz, y, dt)
        d = np.linalg.norm(y - x); total += np.log(d/d0)
        y = x + (y - x) * (d0/d)
    return total / T

def divergence_series(dt=0.005, T=60.0, d0=1e-8):
    x = np.array([1.0, 1.0, 20.0])
    for _ in range(int(100/dt)):
        x = rk4_step(lorenz, x, dt)
    y = x + np.array([d0, 0.0, 0.0])
    ts, ds = [], []
    t = 0.0
    for i in range(int(T/dt)):
        x = rk4_step(lorenz, x, dt); y = rk4_step(lorenz, y, dt); t += dt
        if i % 10 == 0:
            ts.append(t); ds.append(np.linalg.norm(y - x))
    return np.array(ts), np.array(ds)

# ---------------------------------------------------------------- main
def main():
    import os
    cache = f"{OUT}/results.json"
    if os.path.exists(cache):
        with open(cache) as fh:
            prev = json.load(fh)
        lam = np.array(prev["lorenz_lyapunov_spectrum_dt0.005"])
        lam_half = np.array(prev["lorenz_lyapunov_spectrum_dt0.0025"])
        lam1_two = prev["lorenz_lambda1_two_trajectory"]
        dky = prev["kaplan_yorke_dimension"]
        cross = prev["divergence_crossing_times_from_1e-8"]
        ts, ds = divergence_series()
        print("loaded cached Lyapunov results:", lam, dky)
    else:
        print("computing Lyapunov spectrum (Benettin QR)...")
        lam = benettin_qr()
        lam_half = benettin_qr(dt=0.0025)
        lam1_two = two_traj()
        dky = 2 + (lam[0] + lam[1]) / abs(lam[2])
        ts, ds = divergence_series()
        cross = {}
        for thr in [1e-6, 1e-4, 1e-2, 1.0, 10.0]:
            idx = int(np.argmax(ds > thr))
            cross[str(thr)] = float(ts[idx])
    print("lambda:", lam, "D_KY:", dky, "two-traj:", lam1_two)

    boxes = {}
    trajs = {}
    for (name, year, f, x0, dt, ttr, tpl, plab, view) in SYSTEMS:
        A, B = twin(f, x0, dt, ttr, tpl)
        trajs[name] = (A, B)
        boxes[name] = {"min": A.min(axis=0).tolist(), "max": A.max(axis=0).tolist(),
                       "final_separation": float(np.linalg.norm(A[-1]-B[-1]))}
        print(name, "box", np.round(A.min(axis=0), 2), np.round(A.max(axis=0), 2),
              "twin sep end", boxes[name]["final_separation"])

    results = {
        "method": "RK4 fixed step; Benettin QR tangent dynamics (tau=0.5, T=3000, transient 100); cross-checks: dt halved, two-trajectory renormalisation",
        "lorenz_lyapunov_spectrum_dt0.005": lam.tolist(),
        "lorenz_lyapunov_spectrum_dt0.0025": lam_half.tolist(),
        "lorenz_lambda1_two_trajectory": lam1_two,
        "sum_check_exact": -41/3,
        "kaplan_yorke_dimension": float(dky),
        "divergence_crossing_times_from_1e-8": cross,
        "bounding_boxes": boxes,
    }
    with open(f"{OUT}/results.json", "w") as fh:
        json.dump(results, fh, indent=2)

    # ---------------- figure ----------------
    plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK,
                         "axes.edgecolor": GRID, "axes.labelcolor": MUTED,
                         "xtick.color": MUTED, "ytick.color": MUTED})
    fig = plt.figure(figsize=(25.6, 16.0), dpi=100)
    fig.patch.set_facecolor(BG)
    gs = fig.add_gridspec(5, 3, height_ratios=[0.42, 1, 1, 1, 0.72],
                          hspace=0.62, wspace=0.10,
                          left=0.025, right=0.975, top=0.97, bottom=0.03)

    # title block (row 0 spans, drawn as text)
    fig.text(0.025, 0.962, "NINE STRANGE ATTRACTORS — DETERMINISM WITHOUT PREDICTABILITY",
             fontsize=30, fontweight="bold", color=INK, va="top")
    fig.text(0.025, 0.938,
             "Each panel: two trajectories of the same equations, started 0.00000001 apart "
             "(cyan and amber). Computed by RK4 integration — no illustration, no AI art.",
             fontsize=15.5, color=MUTED, va="top")

    axes = []
    for i, (name, year, f, x0, dt, ttr, tpl, plab, view) in enumerate(SYSTEMS):
        r, c = divmod(i, 3)
        ax = fig.add_subplot(gs[r+1, c], projection="3d")
        ax.set_facecolor(PANEL)
        A, B = trajs[name]
        step = max(1, len(A)//9000)
        ax.plot(A[::step, 0], A[::step, 1], A[::step, 2], color=CYAN, lw=0.55, alpha=0.85)
        ax.plot(B[::step, 0], B[::step, 1], B[::step, 2], color=AMBER, lw=0.55, alpha=0.85)
        ax.view_init(elev=view[0], azim=view[1])
        ax.dist = 6.4
        ax.set_title(f"{name} · {year}", fontsize=17, fontweight="bold", color=INK, pad=2)
        ax.text2D(0.5, -0.06, plab, transform=ax.transAxes, ha="center",
                  fontsize=11.5, color=MUTED)
        ax.set_xticks([]); ax.set_yticks([]); ax.set_zticks([])
        for a in (ax.xaxis, ax.yaxis, ax.zaxis):
            a.pane.set_facecolor(PANEL); a.pane.set_edgecolor(GRID)
        ax.grid(False)
        axes.append(ax)

    # footer: divergence inset + text (dedicated bottom row)
    axd = fig.add_axes([0.045, 0.038, 0.27, 0.125])
    axd.set_facecolor(PANEL)
    axd.semilogy(ts, ds, color=CYAN, lw=1.6)
    tt = np.linspace(0, 32, 50)
    axd.semilogy(tt, 1e-8*np.exp(lam[0]*tt), color=AMBER, lw=1.2, ls="--",
                 label=rf"$10^{{-8}}e^{{\lambda t}}$, $\lambda$={lam[0]:.3f}")
    axd.set_xlim(0, 45); axd.set_ylim(1e-9, 1e2)
    axd.set_xlabel("time (Lorenz units)", fontsize=11)
    axd.set_ylabel("separation |δ(t)|", fontsize=11)
    axd.set_title("Lorenz: two beads, 10⁻⁸ apart", fontsize=13, color=INK)
    axd.tick_params(labelsize=9)
    axd.legend(fontsize=10, facecolor=PANEL, edgecolor=GRID, labelcolor=INK)
    for sp in axd.spines.values():
        sp.set_color(GRID)

    foot = (
        r"Lorenz (1963):  $\dot{x}=\sigma(y-x),\quad \dot{y}=x(\rho-z)-y,\quad \dot{z}=xy-\beta z$" + "\n"
        f"Computed here:  λ₁ = {lam[0]:.3f},  λ₂ = {lam[1]:+.3f},  λ₃ = {lam[2]:.2f} per time unit\n"
        f"(Benettin QR, T=3000; two-trajectory check λ₁ = {lam1_two:.3f}; Σλ = −41/3 exactly).\n"
        f"Kaplan–Yorke dimension D = {dky:.2f} — more than a surface, far less than a volume.\n"
        + r"Separations grow as $|\delta(t)| \approx |\delta_0|\,e^{\lambda t}$: from 10⁻⁸" + "\n"
        f"the Lorenz pair is 1 unit apart by t ≈ {cross['1.0']:.0f}, on opposite wings soon after.\n"
        "The same stretching caps day-by-day weather skill at roughly two weeks\n"
        "(Charney et al. 1966; Lorenz 1969; Zhang et al. 2019) — ensembles and\n"
        "coarser scales reach further, but no measurement buys unlimited foresight.\n"
        "Existence of the Lorenz strange attractor at these parameters is a theorem\n"
        "(Tucker 2002, rigorous interval arithmetic — Smale's 14th problem).\n"
        "Every curve above is reproducible from the stated equations."
    )
    fig.text(0.335, 0.190, foot, fontsize=12.0, color=INK, va="top", linespacing=1.38)

    # Banzai small watermark presenter, bottom-right margin
    try:
        img = mpimg.imread(BANZAI)
        im = OffsetImage(img, zoom=0.075)
        ab = AnnotationBbox(im, (0.972, 0.075), xycoords="figure fraction",
                            frameon=False, box_alignment=(1.0, 0.5))
        fig.add_artist(ab)
    except Exception as e:
        print("banzai composite skipped:", e)

    fig.savefig(f"{OUT}/nine-attractors.png", facecolor=BG)
    print("saved", f"{OUT}/nine-attractors.png")

if __name__ == "__main__":
    main()
