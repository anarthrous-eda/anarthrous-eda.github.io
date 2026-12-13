"""Generate the illustrative product imagery for the tool-page mockups.

Every image here is *computed* (a real small solve or simulation), not drawn,
but none of it is output from FYPA / FYSA / FYTA themselves: the pages caption
these as illustrative. Replace them with real captures from the tools.

    python _build/make_images.py mockups/img

Then  python _build/build.py --images  copies the ones the live pages use
into assets/tools/ as WebP.

FYSA's figures (eyes, field, tdr) are now real captures from FYSA, saved in
mockups/img under the same names, so a plain run leaves them alone; name
them (``make_images.py mockups/img field``) only to overwrite the captures.
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from matplotlib.colors import LinearSegmentedColormap, LogNorm, PowerNorm
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

OUT = sys.argv[1] if len(sys.argv) > 1 else "img"
os.makedirs(OUT, exist_ok=True)

BG = "#111318"      # showcase background (dark, like the apps)
INK = "#e6e6e6"
MUTED = "#8a9099"
GRID = "#2a2e36"
THERMAL = LinearSegmentedColormap.from_list(
    "fyta", [(0, "#1b2a8c"), (0.28, "#00a6d6"), (0.52, "#ffe14d"), (0.76, "#ff7a1a"), (1, "#e8261b")])

plt.rcParams.update({
    "font.family": ["Segoe UI", "DejaVu Sans"],
    "font.size": 13,
    "axes.facecolor": BG, "figure.facecolor": BG, "savefig.facecolor": BG,
    "axes.edgecolor": GRID, "axes.labelcolor": MUTED, "text.color": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "grid.color": GRID,
    "axes.spines.top": False, "axes.spines.right": False,
})


def trim(path, pad=18):
    """Crop a render to its content (anything not the flat background colour)."""
    from PIL import Image
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(int)
    bg = a[2, 2]
    diff = np.abs(a - bg).sum(axis=2) > 24
    ys, xs = np.nonzero(diff)
    if len(xs):
        box_ = (max(xs.min() - pad, 0), max(ys.min() - pad, 0),
                min(xs.max() + pad + 1, a.shape[1]), min(ys.max() + pad + 1, a.shape[0]))
        im.crop(box_).save(path, optimize=True)


def save(fig, name, dpi=110, crop=True):
    """crop=False keeps the exact figure size: before/after pairs must match pixel for pixel."""
    path = os.path.join(OUT, name)
    if crop:
        fig.savefig(path, dpi=dpi, bbox_inches="tight", pad_inches=0.25)
    else:
        fig.savefig(path, dpi=dpi)
    plt.close(fig)
    if crop:
        trim(path)
    print("wrote", path)


# ---------------------------------------------------------------- grid solver
def solve_grid(mask, cond, sink, rhs, fixed=None, fixed_val=None, vel=None):
    """Finite-volume solve of  -div(cond grad T) + vel.grad T + sink*T = rhs
    on the cells where mask is True (no flux across the mask edge). Cells in
    `fixed` are held at `fixed_val` (penalty method)."""
    ny, nx = mask.shape
    n = int(mask.sum())
    idx = -np.ones(mask.shape, int)
    idx[mask] = np.arange(n)
    rows, cols, vals = [], [], []
    diag = np.zeros(n)
    for dy, dx in ((0, 1), (1, 0)):
        a = mask[:ny - dy, :nx - dx] & mask[dy:, dx:]
        i = idx[:ny - dy, :nx - dx][a]
        j = idx[dy:, dx:][a]
        c1 = cond[:ny - dy, :nx - dx][a]
        c2 = cond[dy:, dx:][a]
        g = 2 * c1 * c2 / (c1 + c2)
        rows += [i, j]; cols += [j, i]; vals += [-g, -g]
        np.add.at(diag, i, g); np.add.at(diag, j, g)
        if vel is not None:  # first-order upwind advection
            u = vel[dy][:ny - dy, :nx - dx][a]  # vel = (vx, vy): x-links use vx
            up = np.maximum(u, 0); dn = np.maximum(-u, 0)
            # flow i -> j (u > 0): row j gets +up on diag, -up from i
            rows += [j, i]; cols += [i, j]; vals += [-up, -dn]
            np.add.at(diag, j, up); np.add.at(diag, i, dn)
    diag += sink[mask]
    b = rhs[mask].astype(float).copy()
    if fixed is not None:
        pen = 1e10
        f = fixed[mask]
        diag[f] += pen
        b[f] += pen * fixed_val[mask][f]
    rows.append(np.arange(n)); cols.append(np.arange(n)); vals.append(diag)
    A = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    x = spla.spsolve(A.tocsc(), b)
    out = np.full(mask.shape, np.nan)
    out[mask] = x
    return out


def disc(X, Y, cx, cy, r):
    return (X - cx) ** 2 + (Y - cy) ** 2 <= r * r


def box(X, Y, x0, y0, x1, y1):
    return (X >= x0) & (X <= x1) & (Y >= y0) & (Y <= y1)


# ================================================================ FYPA
def fypa_irdrop():
    """DC voltage on a 1 V power plane: one regulator, three BGA loads."""
    nx, ny = 520, 320
    X, Y = np.meshgrid(np.linspace(0, 160, nx), np.linspace(0, 100, ny))
    mask = np.ones((ny, nx), bool)
    mask &= ~box(X, Y, 62, 0, 74, 46)            # a split in the plane
    mask &= ~box(X, Y, 118, 70, 160, 100)        # cut-away corner
    for cx, cy in ((8, 8), (8, 92), (152, 8), (110, 92)):
        mask &= ~disc(X, Y, cx, cy, 4.2)         # mounting holes
    mask &= ~disc(X, Y, 96, 52, 6)
    # via antipads in the BGA fields
    loads = [(40, 72, 16), (100, 30, 18), (136, 46, 14)]
    sinkpads = np.zeros_like(mask)
    for cx, cy, half in loads:
        for gx in np.arange(cx - half + 2, cx + half - 1, 3.2):
            for gy in np.arange(cy - half + 2, cy + half - 1, 3.2):
                mask &= ~disc(X, Y, gx, gy, 0.75)
                sinkpads |= disc(X, Y, gx + 1.6, gy + 1.6, 0.55)
    sinkpads &= mask
    fixed = box(X, Y, 6, 30, 18, 52) & mask       # regulator output pad
    rhs = np.zeros(mask.shape)
    weights = [1.0, 1.6, 0.9]
    for (cx, cy, half), w in zip(loads, weights):
        sel = sinkpads & box(X, Y, cx - half, cy - half, cx + half, cy + half)
        rhs[sel] = -w / sel.sum()
    V = solve_grid(mask, np.ones(mask.shape), np.zeros(mask.shape), rhs * 900,
                   fixed=fixed, fixed_val=np.zeros(mask.shape))
    V = 1.0 + V / np.nanmax(np.abs(V)) * 0.046     # scale: 46 mV worst drop

    fig, ax = plt.subplots(figsize=(14, 8.75))
    ax.set_facecolor(BG)
    im = ax.imshow(np.ma.masked_invalid(V), origin="lower", extent=(0, 160, 0, 100), cmap="viridis",
                   interpolation="bilinear")
    gy, gx = np.gradient(np.nan_to_num(V, nan=1.0))
    J = np.where(mask, np.hypot(gx, gy), 0)
    sx = np.where(mask, -gx, 0); sy = np.where(mask, -gy, 0)
    ax.streamplot(X[0], Y[:, 0], sx, sy, color="white", linewidth=0.5, density=1.6, arrowsize=0.6)
    ax.contour(X, Y, np.nan_to_num(V, nan=np.nan), levels=12, colors="black", linewidths=0.4, alpha=0.35)
    for cx, cy, half in loads:
        ax.add_patch(plt.Rectangle((cx - half, cy - half), 2 * half, 2 * half, fill=False,
                                   ec="#9fb8ff", lw=1.6, ls=(0, (4, 3))))
        ax.plot([cx], [cy], marker="v", ms=15, mfc="#29a3ff", mec="#0b1b6b", mew=2)
    ax.plot([12], [41], marker="^", ms=17, mfc="#ff3b2f", mec="#5a0b06", mew=2)
    ax.set_xlim(0, 160); ax.set_ylim(0, 100); ax.axis("off")
    save(fig, "fypa-irdrop.png")


BEFORE_CAPS = [(22e-6, 3e-3, 2), (4.7e-6, 4e-3, 4), (1e-6, 6e-3, 6), (100e-9, 15e-3, 8)]
AFTER_CAPS = [(22e-6, 3e-3, 8), (4.7e-6, 4e-3, 10), (1e-6, 6e-3, 14), (220e-9, 12e-3, 14), (47e-9, 20e-3, 10)]


def pdn_impedance(f, good):
    """|Z| at a load: regulator, bulk, MLCC banks (ESR, ESL + mounting), spreading
    inductance to the load, and a lossy plane-pair capacitance."""
    w = 2 * np.pi * f

    def br(R, L, C=None):
        z = R + 1j * w * L
        return z + (1 / (1j * w * C) if C else 0)
    caps, mount, Ls = (AFTER_CAPS, 0.3e-9, 9e-12) if good else (BEFORE_CAPS, 0.9e-9, 30e-12)
    ys = [1 / br(0.8e-3, 8e-9), 4 / br(12e-3, 3e-9, 330e-6)]
    ys += [n / br(R, 0.35e-9 + mount, C) for C, R, n in caps]
    zc = 1 / sum(ys)
    yp = 1 / (0.05 + 1 / (1j * w * 25e-9))
    return np.abs(1 / (1 / (zc + 1j * w * Ls) + yp))


def fypa_impedance():
    f = np.logspace(4, np.log10(3e8), 1600)
    fk = 30e6
    target = np.where(f < fk, 5e-3, 5e-3 * f / fk)    # 5 mΩ, rising above 30 MHz
    zb, za = pdn_impedance(f, False), pdn_impedance(f, True)
    nb, na = sum(c[2] for c in BEFORE_CAPS), sum(c[2] for c in AFTER_CAPS)

    def frame(ax):
        ax.set_xscale("log"); ax.set_yscale("log")
        ax.set_xlim(1e4, 3e8); ax.set_ylim(2e-4, 2e-1)
        ax.grid(True, which="major", lw=0.8); ax.grid(True, which="minor", lw=0.3, alpha=0.5)
        ax.set_xlabel("Frequency (Hz)"); ax.set_ylabel("|Z| at U4 (Ω)")
        ax.fill_between(f, target, 1, color="#ff5c7a", alpha=0.07, lw=0)
        ax.plot(f, target, color="#ff5c7a", lw=2, ls=(0, (6, 4)))
        ax.text(1.3e4, 5.7e-3, "target 5 mΩ", color="#ff8da3", fontsize=12)

    for name, z, col, lab in (("before", zb, "#fde725", f"Before: {nb} capacitors, 0.9 nH mounting"),
                              ("after", za, "#35b779", f"After: {na} capacitors, 0.3 nH mounting")):
        fig, ax = plt.subplots(figsize=(12, 6.2))
        frame(ax)
        ax.plot(f, z, color=col, lw=3)
        r = z / target
        k = int(np.argmax(r))
        if r[k] > 1:
            ax.plot(f[k], z[k], marker="v", ms=13, color="#ff5c7a", mec=BG, mew=2)
            ax.annotate(f"{z[k] * 1e3:.0f} mΩ at {f[k] / 1e6:.0f} MHz\n{r[k]:.1f}× over target",
                        (f[k], z[k]), xytext=(-150, 14), textcoords="offset points", color=INK, fontsize=12)
        else:
            ax.text(1.2e5, 1.1e-3, f"under target everywhere (worst {r[k]:.0%})", color="#7fe0a8", fontsize=12)
        ax.set_title(lab, loc="left", color=INK, fontsize=14, pad=12)
        fig.subplots_adjust(left=0.085, right=0.975, bottom=0.12, top=0.9)
        save(fig, f"fypa-z-{name}.png", crop=False)

    fig, ax = plt.subplots(figsize=(12, 6.2))
    frame(ax)
    ax.plot(f, zb, color="#fde725", lw=2.2, alpha=0.9)
    ax.plot(f, za, color="#35b779", lw=3)
    i = np.searchsorted(f, 6e7)
    ax.text(f[i], zb[i] * 1.35, "before", color="#fde725", fontsize=13, ha="right")
    i = np.searchsorted(f, 3e6)
    ax.text(f[i], za[i] * 0.5, "after", color="#35b779", fontsize=13)
    save(fig, "fypa-z-compare.png")


# ================================================================ FYSA
def prbs7(n):
    s = 0x7F
    out = []
    for _ in range(n):
        b = ((s >> 6) ^ (s >> 5)) & 1
        s = ((s << 1) | b) & 0x7F
        out.append(b)
    return np.array(out)


LOSS = (0.36, 0.15)
CTLE = (1.6e9, 4e9, 16e9)   # tuned: eye opening 0.05 -> 0.67


def fysa_eyes(render=True):
    from scipy.ndimage import gaussian_filter
    ui, sps = 100e-12, 64                       # 10 Gb/s
    bits = np.tile(prbs7(127), 40)
    nrz = np.repeat(2.0 * bits - 1, sps)
    npad = 1 << int(np.ceil(np.log2(len(nrz) * 1.2)))
    f = np.fft.rfftfreq(npad, ui / sps)
    fg = f / 1e9
    tx = np.exp(-(f / 14e9) ** 2)                                   # edge rate
    loss = np.exp(-(LOSS[0] * np.sqrt(fg) + LOSS[1] * fg))                # skin + dielectric
    echo = 1 + 0.05 * np.exp(-2j * np.pi * f * 330e-12) - 0.025 * np.exp(-2j * np.pi * f * 540e-12)
    H = tx * loss * echo
    ctle = (1 + 1j * f / CTLE[0]) / ((1 + 1j * f / CTLE[1]) * (1 + 1j * f / CTLE[2]))
    X = np.fft.rfft(nrz, npad)
    rng = np.random.default_rng(3)
    up = 4
    for name, HH in (("raw", H), ("ctle", H * ctle)):
        y = np.fft.irfft(X * HH, npad)[: len(nrz)]
        pulse = np.fft.irfft(np.fft.rfft(np.r_[np.ones(sps), np.zeros(npad - sps)]) * HH, npad)
        cur = int(np.argmax(pulse)) - sps // 2
        y = y / np.percentile(np.abs(y), 99.5)
        y += rng.normal(0, 0.012, y.shape)
        t = np.arange(-sps, sps + 1)
        tf = np.linspace(-sps, sps, 2 * sps * up + 1)
        xs, ys, centre = [], [], []
        for k in range(12, len(bits) - 4):
            c = k * sps + cur + sps // 2 + rng.normal(0, 1.0)
            j = int(np.floor(c))
            seg = np.interp(tf + (c - j), t, y[j + t])
            xs.append(tf / sps); ys.append(seg)
            centre.append((bits[k], seg[len(seg) // 2]))
        ones = [v for b, v in centre if b]; zeros = [v for b, v in centre if not b]
        print(f"eye {name}: opening {min(ones) - max(zeros):+.2f} of swing {np.mean(ones) - np.mean(zeros):.2f}")
        xs = np.concatenate(xs); ys = np.concatenate(ys)
        if not render:
            continue
        hb = 1 / (sps * up)
        Hh, _, _ = np.histogram2d(xs, ys, bins=(2 * sps * up + 1, 420), range=((-1 - hb, 1 + hb), (-1.25, 1.25)))
        Hh = gaussian_filter(Hh, (1.2, 1.0))
        fig = plt.figure(figsize=(11, 6.9))
        ax = fig.add_axes([0, 0, 1, 1]); ax.set_facecolor("#08070c"); fig.set_facecolor("#08070c")
        cmap = plt.get_cmap("plasma").copy(); cmap.set_bad("#08070c")
        vmax = np.percentile(Hh, 99.7)
        Hh = np.ma.masked_less(Hh, 0.02)
        ax.imshow(Hh.T, origin="lower", extent=(-1, 1, -1.25, 1.25), aspect="auto", cmap=cmap,
                  norm=PowerNorm(0.42, vmin=0, vmax=vmax), interpolation="bilinear")
        for v in (-0.5, 0, 0.5):
            ax.axvline(v, color="#ffffff", alpha=0.06, lw=1)
        ax.axhline(0, color="#ffffff", alpha=0.08, lw=1)
        ax.set_xlim(-1, 1); ax.set_ylim(-1.25, 1.25); ax.axis("off")
        fig.savefig(os.path.join(OUT, f"fysa-eye-{name}.png"), dpi=110, facecolor="#08070c")
        plt.close(fig)
        print("wrote", f"fysa-eye-{name}.png")


def fysa_field():
    """Odd-mode potential around an edge-coupled microstrip pair (2D Laplace)."""
    W, Hd, h, w, s, t = 3.0, 1.3, 0.20, 0.16, 0.16, 0.035
    nx, ny = 600, 260
    X, Y = np.meshgrid(np.linspace(0, W, nx), np.linspace(0, Hd, ny))
    eps = np.where(Y <= h, 4.3, 1.0)
    mask = np.ones((ny, nx), bool)
    cx = W / 2
    left = box(X, Y, cx - s / 2 - w, h, cx - s / 2, h + t)
    right = box(X, Y, cx + s / 2, h, cx + s / 2 + w, h + t)
    gnd = Y <= 1e-9
    top = Y >= Hd - 1e-9
    fixed = left | right | gnd | top
    val = np.where(left, 1.0, np.where(right, -1.0, 0.0))
    phi = solve_grid(mask, eps, np.zeros(mask.shape), np.zeros(mask.shape), fixed=fixed, fixed_val=val)
    gy, gx = np.gradient(phi, Hd / (ny - 1), W / (nx - 1))
    E = np.hypot(gx, gy)
    fig = plt.figure(figsize=(14, 6.06))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_facecolor("#08070c"); fig.set_facecolor("#08070c")
    ax.imshow(E, origin="lower", extent=(0, W, 0, Hd), cmap="plasma",
              norm=LogNorm(vmin=0.06, vmax=E.max() * 0.6), interpolation="bilinear")
    ax.contour(X, Y, phi, levels=np.linspace(-0.9, 0.9, 13), colors="white", linewidths=0.6, alpha=0.30)
    ax.streamplot(X[0], Y[:, 0], -gx, -gy, color=(1, 1, 1, 0.5), linewidth=0.6, density=1.0,
                  arrowsize=0.5, broken_streamlines=False)
    ax.axhline(h, color="#ffffff", alpha=0.35, lw=1, ls=(0, (5, 4)))
    ax.add_patch(plt.Rectangle((0, -0.02), W, 0.02, color="#c87533"))
    for x0 in (cx - s / 2 - w, cx + s / 2):
        ax.add_patch(plt.Rectangle((x0, h), w, t, color="#e8955a", ec="#3a1a08", lw=1))
    ax.set_xlim(cx - 0.95, cx + 0.95); ax.set_ylim(-0.02, 0.8); ax.axis("off")
    fig.savefig(os.path.join(OUT, "fysa-field.png"), dpi=110, facecolor="#08070c")
    plt.close(fig)
    print("wrote fysa-field.png")


def fysa_tdr():
    x = np.linspace(0, 120, 2400)
    z = 50 + 1.6 * np.sin(x / 2.3) * np.exp(-((x - 30) / 60) ** 2) * 0.5 + 1.8
    def bump(c, wd, a):
        return a * np.exp(-((x - c) / wd) ** 2)
    z += bump(4, 1.2, -7) + bump(61, 1.6, -10.5) + bump(64, 1.0, 4.5)
    z += 6.2 / (1 + np.exp(-(x - 82) / 0.7)) - 6.2 / (1 + np.exp(-(x - 95) / 0.7))
    z += bump(118, 1.5, -6)
    fig, ax = plt.subplots(figsize=(12, 5.6))
    ax.axhspan(45, 55, color="#fca636", alpha=0.08, lw=0)
    ax.axhline(50, color=MUTED, lw=1, ls=(0, (4, 4)))
    ax.text(1, 55.6, "target 50 Ω ± 10 %", color=MUTED, fontsize=12)
    ax.plot(x, z, color="#fca636", lw=2.8)
    ax.axvline(61, color="#f0f921", lw=1.2, alpha=0.8)
    ax.plot([61], [z[np.searchsorted(x, 61)]], "o", ms=10, color="#f0f921", mec=BG, mew=2)
    ax.annotate("41.4 Ω  at 61.0 mm\nvia U7, L1 → L6", (61, z[np.searchsorted(x, 61)]), xytext=(14, -40),
                textcoords="offset points", color=INK, fontsize=12)
    ax.annotate("neck-down under BGA", (88, 58.3), xytext=(0, 14), textcoords="offset points",
                ha="center", color=MUTED, fontsize=12)
    ax.annotate("connector", (4, 45), xytext=(10, -28), textcoords="offset points", color=MUTED, fontsize=12)
    ax.set_xlim(0, 120); ax.set_ylim(36, 64)
    ax.set_xlabel("Distance along net (mm)"); ax.set_ylabel("Impedance (Ω)")
    ax.grid(True, lw=0.7)
    save(fig, "fysa-tdr.png")


# ================================================================ FYTA
def board_temperature(nx=300, ny=220, heatsink=False, airflow=False):
    Lx, Ly = 100.0, 75.0
    X, Y = np.meshgrid(np.linspace(0, Lx, nx), np.linspace(0, Ly, ny))
    dx = Lx / (nx - 1)
    mask = np.ones((ny, nx), bool)
    parts = [  # (x0, y0, x1, y1, watts)
        (42, 30, 54, 42, 3.2),   # QFN processor
        (12, 52, 22, 60, 1.1),   # regulator
        (70, 14, 78, 20, 0.6),
        (74, 52, 86, 58, 0.9),
        (20, 12, 26, 18, 0.35),
    ]
    q = np.zeros(mask.shape)
    for x0, y0, x1, y1, pw in parts:
        sel = box(X, Y, x0, y0, x1, y1)
        q[sel] = pw / sel.sum()
    kt = 0.03 / (dx * 1e-3) ** 2 * (dx * 1e-3) ** 2   # W/K per cell link (sheet conductance)
    hA = 2 * 12.0 * (dx * 1e-3) ** 2                  # W/K per cell to air, both faces
    sink = np.full(mask.shape, hA)
    vel = None
    if heatsink:
        sel = box(X, Y, 40, 28, 56, 44)
        sink[sel] += hA * 5
    if airflow:
        Ux = 0.02
        cxo, cyo, R = 48.0, 36.0, 9.0
        r2 = (X - cxo) ** 2 + (Y - cyo) ** 2
        r2 = np.maximum(r2, R * R)
        vx = Ux * (1 - R * R * ((X - cxo) ** 2 - (Y - cyo) ** 2) / r2 ** 2)
        vy = Ux * (-2 * R * R * (X - cxo) * (Y - cyo) / r2 ** 2)
        vel = (vx, vy)
        sink = sink * 1.6
    T = 25 + solve_grid(mask, np.full(mask.shape, kt), sink, q, vel=vel)
    return X, Y, T, parts


def fyta_relief():
    X, Y, T, parts = board_temperature(nx=200, ny=150)
    fig = plt.figure(figsize=(14, 9))
    ax = fig.add_axes([-0.12, -0.15, 1.24, 1.3], projection="3d")
    ax.set_facecolor(BG)
    norm = plt.Normalize(T.min(), T.max())
    ax.plot_surface(X, Y, T, facecolors=THERMAL(norm(T)), rstride=1, cstride=1, linewidth=0,
                    antialiased=False, shade=False)
    ax.plot_wireframe(X, Y, T + 0.15, rstride=6, cstride=6, color="black", linewidth=0.35, alpha=0.35)
    ax.set_box_aspect((100, 75, 42))
    ax.view_init(elev=32, azim=-58)
    ax.set_axis_off()
    save(fig, "fyta-relief.png", dpi=105)
    return T


def fyta_airflow():
    X, Y, T, parts = board_temperature(airflow=True)
    fig, ax = plt.subplots(figsize=(13, 9.75))
    ax.imshow(T, origin="lower", extent=(0, 100, 0, 75), cmap=THERMAL, interpolation="bilinear")
    cxo, cyo, R = 48.0, 36.0, 9.0
    xx, yy = np.meshgrid(np.linspace(0, 100, 200), np.linspace(0, 75, 150))
    r2 = np.maximum((xx - cxo) ** 2 + (yy - cyo) ** 2, R * R)
    vx = 1 - R * R * ((xx - cxo) ** 2 - (yy - cyo) ** 2) / r2 ** 2
    vy = -2 * R * R * (xx - cxo) * (yy - cyo) / r2 ** 2
    inside = (xx - cxo) ** 2 + (yy - cyo) ** 2 < R * R
    vx[inside] = np.nan; vy[inside] = np.nan
    ax.streamplot(xx, yy, vx, vy, color=(1, 1, 1, 0.6), linewidth=0.8, density=1.5, arrowsize=0.9)
    for x0, y0, x1, y1, _ in parts:
        ax.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec="black", lw=2))
    ax.add_patch(plt.Circle((cxo, cyo), R * 0.98, fill=False, ec="white", lw=1.4, ls=(0, (3, 3))))
    ax.set_xlim(0, 100); ax.set_ylim(0, 75); ax.axis("off")
    save(fig, "fyta-airflow.png")


def fyta_scenarios():
    res = {}
    for name, hs in (("before", False), ("after", True)):
        res[name] = board_temperature(heatsink=hs)
    vmin = min(r[2].min() for r in res.values()); vmax = max(r[2].max() for r in res.values())
    for name, (X, Y, T, parts) in res.items():
        fig, ax = plt.subplots(figsize=(13, 9.75))
        ax.imshow(T, origin="lower", extent=(0, 100, 0, 75), cmap=THERMAL, vmin=vmin, vmax=vmax,
                  interpolation="bilinear")
        for x0, y0, x1, y1, _ in parts:
            ax.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec="black", lw=2))
        if name == "after":
            ax.add_patch(plt.Rectangle((40, 28), 16, 16, fill=False, ec="white", lw=2, ls=(0, (4, 3))))
        k = np.unravel_index(np.argmax(T), T.shape)
        ax.plot(X[k], Y[k], marker="o", ms=11, mfc="white", mec="black", mew=2)
        ax.text(X[k] + 3, Y[k] + 3, f"{T.max():.0f} °C", color="white", fontsize=22, weight="bold",
                path_effects=[__import__("matplotlib.patheffects").patheffects.withStroke(linewidth=4, foreground="black")])
        ax.set_xlim(0, 100); ax.set_ylim(0, 75); ax.axis("off")
        fig.subplots_adjust(0, 0, 1, 1)
        save(fig, f"fyta-scenario-{name}.png", crop=False)


def fyta_heatsink():
    fig = plt.figure(figsize=(12, 9))
    ax = fig.add_axes([-0.1, -0.1, 1.2, 1.2], projection="3d")
    ax.set_facecolor(BG)
    faces, colours = [], []

    def cuboid(x0, y0, z0, dx, dy, dz, color):
        x1, y1, z1 = x0 + dx, y0 + dy, z0 + dz
        quads = [
            [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)],
            [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)],
            [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)],
            [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)],
            [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],
        ]
        for q, s in zip(quads, (1.0, 0.8, 0.62, 0.62, 0.8)):
            faces.append(q)
            colours.append(tuple(np.clip(np.array(color[:3]) * s, 0, 1)) + (1,))

    cuboid(-22, -22, -1.6, 84, 84, 1.6, THERMAL(0.1))         # the board
    cuboid(6, 6, 0, 28, 28, 1.2, THERMAL(0.97))               # the part
    base_t, fins, nz, fin_h = 4.0, 9, 16, 30.0
    cuboid(0, 0, 1.2, 40, 40, base_t, THERMAL(0.88))
    pitch = 40 / fins
    for i in range(fins):
        x0 = i * pitch + (pitch - 1.4) / 2
        edge = 1 - 0.22 * abs(i - (fins - 1) / 2) / ((fins - 1) / 2)
        for k in range(nz):
            z0 = 1.2 + base_t + k * fin_h / nz
            frac = np.cosh(2.4 * (1 - (k + 0.5) / nz)) / np.cosh(2.4)
            cuboid(x0, 0, z0, 1.4, 40, fin_h / nz, THERMAL(0.22 + 0.66 * frac * edge))
    ax.add_collection3d(Poly3DCollection(faces, facecolors=colours, edgecolors=(0, 0, 0, 0.45),
                                         linewidths=0.35))
    ax.set_xlim(-22, 62); ax.set_ylim(-22, 62); ax.set_zlim(-2, 40)
    ax.set_box_aspect((84, 84, 42))
    ax.view_init(elev=26, azim=-56)
    ax.set_axis_off()
    save(fig, "fyta-heatsink.png", dpi=100)


if __name__ == "__main__":
    which = set(sys.argv[2:])
    jobs = {
        "irdrop": fypa_irdrop, "impedance": fypa_impedance,
        "eyes": fysa_eyes, "field": fysa_field, "tdr": fysa_tdr,
        "relief": fyta_relief, "airflow": fyta_airflow, "scenarios": fyta_scenarios, "heatsink": fyta_heatsink,
    }
    real = {"eyes", "field", "tdr"}      # FYSA: real captures now, see the docstring
    for k, fn in jobs.items():
        if k in which or (not which and k not in real):
            fn()
