#
#
#   bubble sort anime
#
#   bubble_sort_anime.py
#

import matplotlib.animation as animation
import matplotlib.pyplot as plt
import matplotlib_fontja  # noqa: F401
import random

def bubble_sort_steps(arr):
    """バブルソートの各ステップの状態を返すジェネレータ"""
    a = arr.copy()
    n = len(a)
    # 初期状態
    yield a.copy(), (-1, -1), False, n

    for i in range(n - 1):
        swapped = False
        boundary = n - i  # このインデックス以降は確定済み
        for j in range(n - 1 - i):
            # 1. 比較中のペアをハイライト
            yield a.copy(), (j, j + 1), False, boundary

            if a[j] > a[j + 1]:
                # 2. 要素を交換してハイライト
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
                yield a.copy(), (j, j + 1), True, boundary

        # 1パスで一度も交換が起きなければソート完了（早期終了）
        if not swapped:
            break

    # 最終状態（すべて確定色にする）
    yield a.copy(), (-1, -1), False, 0

# --- 初期データの準備 ---
N = 15
data = random.sample(range(5, 60), N)

# --- グラフのセットアップ ---
fig, ax = plt.subplots(figsize=(8, 4.5))
bars = ax.bar(range(N), data, color="skyblue", edgecolor="black")
ax.set_xlim(-0.6, N - 0.4)
ax.set_ylim(0, max(data) + 8)
ax.set_title("Bubble Sort Visualization")
status_text = ax.text(0.02, 0.92, "", transform=ax.transAxes)

# ステップ数をカウントするための変数
step_count = 0

def update(frame):
    global step_count
    arr, (idx1, idx2), is_swapped, boundary = frame
    step_count += 1

    for idx, (bar, val) in enumerate(zip(bars, arr)):
        bar.set_height(val)
        # 状態に応じた色分け
        if idx in (idx1, idx2):
            # 交換時は赤、比較のみはオレンジ
            bar.set_color("tomato" if is_swapped else "gold")
        elif idx >= boundary:
            # 確定済み要素は緑
            bar.set_color("mediumseagreen")
        else:
            # 未確定要素は水色
            bar.set_color("skyblue")

    action = "Swap!" if is_swapped else ("Compare" if idx1 != -1 else "Done")
    status_text.set_text(f"Step: {step_count} | Action: {action}")
    return list(bars) + [status_text]

# --- アニメーションの実行 ---
ani = animation.FuncAnimation(
    fig,
    update,
    frames=bubble_sort_steps(data),
    interval=150,       # フレーム間隔 (ミリ秒)
    repeat=False,
    cache_frame_data=False
)

# GIFとして保存したい場合は以下のコメントアウトを解除（pillowが必要）
# ani.save("bubble_sort.gif", writer="pillow", fps=10)

plt.tight_layout()
plt.show()
