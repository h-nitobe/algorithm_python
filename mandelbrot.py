#
#   マンデルブロ集合
#   Mandelbrot set
#
#   mandelbrot.py
#


import matplotlib.pyplot as plt
import numpy as np


def mandelbrot_smooth(
    xmin=-2.2,
    xmax=0.8,
    ymin=-1.2,
    ymax=1.2,
    width=1200,
    height=960,
    max_iter=200,
):
    re = np.linspace(xmin, xmax, width)
    im = np.linspace(ymin, ymax, height)
    c = re[None, :] + 1j * im[:, None]

    z = np.zeros_like(c, dtype=np.complex128)
    escaped = np.zeros(c.shape, dtype=bool)
    smooth_iter = np.zeros(c.shape, dtype=np.float64)

    for i in range(max_iter):
        mask = ~escaped
        z[mask] = z[mask] ** 2 + c[mask]
        mag = np.abs(z)
        newly_escaped = mask & (mag > 2.0)

        # 発散境界の縞模様を抑える連続反復数
        smooth_iter[newly_escaped] = (
            i + 1 - np.log2(np.log2(np.maximum(mag[newly_escaped], 1.0001)))
        )
        escaped |= newly_escaped
        if escaped.all():
            break

    # 集合内部（未発散）は 0 にして黒く抜く
    smooth_iter[~escaped] = 0.0
    return smooth_iter


img = mandelbrot_smooth()
colored = np.where(img == 0, 0.0, np.log1p(img))

fig, ax = plt.subplots(figsize=(10, 8), dpi=150)
ax.imshow(colored, cmap="magma", origin="lower", extent=[-2.2, 0.8, -1.2, 1.2])
ax.set_axis_off()
plt.tight_layout(pad=0)
plt.savefig("mandelbrot.png", bbox_inches="tight", pad_inches=0)
plt.show()
