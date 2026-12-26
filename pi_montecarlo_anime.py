#
#   pi モンテカルロ アニメーション
#
#   pi_montecarlo_anime.py
#

import matplotlib.animation as animation
import matplotlib.pyplot as plt
import numpy as np

N_FRAMES = 120
PER_FRAME = 50
TOTAL = N_FRAMES * PER_FRAME

rng = np.random.default_rng(42)
xs = rng.random(TOTAL)
ys = rng.random(TOTAL)
inside = (xs**2 + ys**2) <= 1.0

fig, (ax_pts, ax_pi) = plt.subplots(1, 2, figsize=(10, 4.5))

# 左: 散布図と四分円
theta = np.linspace(0, np.pi / 2, 200)
ax_pts.plot(np.cos(theta), np.sin(theta), "k-", lw=1.5)
ax_pts.set_xlim(0, 1)
ax_pts.set_ylim(0, 1)
ax_pts.set_aspect("equal")
ax_pts.set_title("Monte Carlo Points")
sc_in = ax_pts.scatter([], [], s=8, c="tab:blue", alpha=0.7)
sc_out = ax_pts.scatter([], [], s=8, c="tab:orange", alpha=0.7)

# 右: π の収束推移
ax_pi.axhline(np.pi, color="red", linestyle="--", lw=1.2, label="pi")
ax_pi.set_xlim(0, TOTAL)
ax_pi.set_ylim(2.4, 3.8)
ax_pi.set_xlabel("Samples")
ax_pi.set_ylabel("Estimated pi")
ax_pi.legend(loc="upper right")
(line_pi,) = ax_pi.plot([], [], color="tab:green", lw=1.5)
title_pi = ax_pi.set_title("pi ≈ ...")

counts = np.arange(1, TOTAL + 1)
pi_est = 4.0 * np.cumsum(inside) / counts


def update(frame):
    k = (frame + 1) * PER_FRAME
    x_sub, y_sub, in_sub = xs[:k], ys[:k], inside[:k]

    sc_in.set_offsets(np.column_stack([x_sub[in_sub], y_sub[in_sub]]))
    sc_out.set_offsets(np.column_stack([x_sub[~in_sub], y_sub[~in_sub]]))

    line_pi.set_data(counts[:k], pi_est[:k])
    title_pi.set_text(f"n={k}, pi ≈ {pi_est[k - 1]:.5f}")
    return sc_in, sc_out, line_pi, title_pi


ani = animation.FuncAnimation(fig, update, frames=N_FRAMES, interval=40, blit=False)
plt.tight_layout()
plt.show()

# GIF/MP4 保存したい場合（Pillow / ffmpeg が必要）
# ani.save("pi_montecarlo.gif", writer="pillow", fps=25)
