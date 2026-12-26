#
#   Buffon's needle problem
#   pi_buffon.py
#

import matplotlib.pyplot as plt
import matplotlib_fontja  # noqa: F401
import numpy as np

# パラメータ設定 (d = 2l の場合、交わる確率は 1 / pi)
N = 2000  # 針を落とす総回数
d = 2.0  # 平行線の間隔
l = 1.0  # 針の長さ
area_size = 10.0  # 描画エリアの広さ (0 〜 10)

# 再現性のための乱数シード（毎回変えたい場合は削除）
np.random.seed(42)

# 1. 針の中心座標 (x, y) と角度 theta を一様乱数で生成
x_center = np.random.uniform(0, area_size, N)
y_center = np.random.uniform(0, area_size, N)
theta = np.random.uniform(0, np.pi, N)

# 2. 針の両端の座標を計算
dx = (l / 2) * np.cos(theta)
dy = (l / 2) * np.sin(theta)
x1, x2 = x_center - dx, x_center + dx
y1, y2 = y_center - dy, y_center + dy

# 3. 平行線 (y = 0, 2, 4, ...) と交わったかの判定
# 両端の y 座標を間隔 d で割った商（何番目の区間にいるか）が異なれば線をまたいでいる
is_cross = np.floor(y1 / d) != np.floor(y2 / d)

# 4. 試行回数ごとの pi 推定値の推移を計算
cumulative_hits = np.cumsum(is_cross)
trials = np.arange(1, N + 1)
# ゼロ除算を避けて推定値を計算 (pi ≈ 2 * l * n / (d * hits))
pi_estimates = np.where(
    cumulative_hits > 0, (2 * l * trials) / (d * cumulative_hits), np.nan
)

# --- グラフ描画 ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.5))

# 左側：針の落下シミュレーションの様子（見やすさのため最大500本まで描画）
draw_limit = min(N, 500)
for y_line in np.arange(0, area_size + d, d):
  ax1.axhline(y_line, color="black", linewidth=1, linestyle="-", alpha=0.6)

for i in range(draw_limit):
  color = "crimson" if is_cross[i] else "royalblue"
  ax1.plot([x1[i], x2[i]], [y1[i], y2[i]], color=color, linewidth=1.2, alpha=0.8)

ax1.set_xlim(0, area_size)
ax1.set_ylim(0, area_size)
ax1.set_aspect("equal")
ax1.set_title(
    f"ビュフォンの針 (最初の {draw_limit} ドロップ)\n赤：交差あり | 青：交差なし"
)
ax1.set_xlabel("x")
ax1.set_ylabel("y")

# 右側：試行回数と円周率の推定値の推移
ax2.plot(trials, pi_estimates, color="teal", label="推定 $\pi$")
ax2.axhline(
    np.pi, color="orange", linestyle="--", linewidth=1.5, label="真の $\pi$"
)
ax2.set_ylim(2.0, 4.5)
ax2.set_title(f"$\pi$ への収束(最終: {pi_estimates[-1]:.5f})")
ax2.set_xlabel("試行回数 (N)")
ax2.set_ylabel("推定 $\pi$")
ax2.grid(True, linestyle=":", alpha=0.7)
ax2.legend()

plt.tight_layout()
plt.show()
