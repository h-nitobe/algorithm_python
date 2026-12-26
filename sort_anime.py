#
#   sort_anime.py
#
import matplotlib.animation as animation
import matplotlib.pyplot as plt
import matplotlib_fontja  # noqa: F401
import random

# --- 1. 各ソートアルゴリズムのジェネレータ定義 ---

def bubble_sort_steps(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n - 1):
        swapped = False
        boundary = n - i
        for j in range(n - 1 - i):
            colors = ["mediumseagreen" if k >= boundary else "skyblue" for k in range(n)]
            colors[j] = colors[j + 1] = "gold"
            yield a.copy(), colors, "Compare"
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
                colors[j] = colors[j + 1] = "tomato"
                yield a.copy(), colors, "Swap"
        if not swapped:
            break
    yield a.copy(), ["mediumseagreen"] * n, "Done"

def selection_sort_steps(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            colors = ["mediumseagreen" if k < i else "skyblue" for k in range(n)]
            colors[min_idx] = "mediumpurple"
            colors[j] = "gold"
            yield a.copy(), colors, "Scanning"
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
        colors = ["mediumseagreen" if k <= i else "skyblue" for k in range(n)]
        colors[i] = colors[min_idx] = "tomato"
        yield a.copy(), colors, "Swap"
    yield a.copy(), ["mediumseagreen"] * n, "Done"

def insertion_sort_steps(arr):
    a = arr.copy()
    n = len(a)
    for i in range(1, n):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            colors = ["mediumseagreen" if k <= i else "skyblue" for k in range(n)]
            colors[j] = "tomato"
            colors[j + 1] = "gold"
            yield a.copy(), colors, "Shift"
            j -= 1
        a[j + 1] = key
        colors = ["mediumseagreen" if k <= i else "skyblue" for k in range(n)]
        colors[j + 1] = "tomato"
        yield a.copy(), colors, "Insert"
    yield a.copy(), ["mediumseagreen"] * n, "Done"

def quick_sort_steps(arr):
    a = arr.copy()
    n = len(a)
    fixed = set()

    def _quick(low, high):
        if low > high:
            return
        if low == high:
            fixed.add(low)
            return
        pivot = a[high]
        i = low
        for j in range(low, high):
            colors = ["mediumseagreen" if k in fixed else "skyblue" for k in range(n)]
            colors[high] = "mediumpurple"
            colors[i] = "orange"
            colors[j] = "gold"
            yield a.copy(), colors, "Partition"
            if a[j] < pivot:
                a[i], a[j] = a[j], a[i]
                colors[i] = colors[j] = "tomato"
                yield a.copy(), colors, "Swap"
                i += 1
        a[i], a[high] = a[high], a[i]
        fixed.add(i)
        colors = ["mediumseagreen" if k in fixed else "skyblue" for k in range(n)]
        colors[i] = "tomato"
        yield a.copy(), colors, "Pivot Fixed"
        yield from _quick(low, i - 1)
        yield from _quick(i + 1, high)

    yield from _quick(0, n - 1)
    yield a.copy(), ["mediumseagreen"] * n, "Done"

def merge_sort_steps(arr):
    a = arr.copy()
    n = len(a)

    def _merge(left, right):
        if right - left <= 1:
            return
        mid = (left + right) // 2
        yield from _merge(left, mid)
        yield from _merge(mid, right)

        merged = []
        i, j = left, mid
        while i < mid and j < right:
            colors = ["skyblue"] * n
            for k in range(left, right):
                colors[k] = "palegreen"
            colors[i] = colors[j] = "gold"
            yield a.copy(), colors, "Compare"
            if a[i] <= a[j]:
                merged.append(a[i])
                i += 1
            else:
                merged.append(a[j])
                j += 1
        merged.extend(a[i:mid])
        merged.extend(a[j:right])

        for offset, val in enumerate(merged):
            a[left + offset] = val
            colors = ["skyblue"] * n
            for k in range(left, left + offset + 1):
                colors[k] = "mediumseagreen"
            colors[left + offset] = "tomato"
            yield a.copy(), colors, "Write"

    yield from _merge(0, n)
    yield a.copy(), ["mediumseagreen"] * n, "Done"

# --- 2. 並走アニメーション実行処理 ---

def run_all_sorts(n=20, interval=80, save_gif=False):
    # 全アルゴリズムで同一の初期データを使用
    base_data = random.sample(range(5, 80), n)

    algorithms = [
        ("Bubble Sort", bubble_sort_steps),
        ("Selection Sort", selection_sort_steps),
        ("Insertion Sort", insertion_sort_steps),
        ("Quick Sort", quick_sort_steps),
        ("Merge Sort", merge_sort_steps),
    ]

    # 2行×3列のサブプロットを作成（最後の1枠は凡例スペースとして活用）
    fig, axes = plt.subplots(2, 3, figsize=(14, 7.5))
    axes_flat = axes.flatten()

    states = []
    for idx, (name, gen_func) in enumerate(algorithms):
        ax = axes_flat[idx]
        bars = ax.bar(range(n), base_data, color="skyblue", edgecolor="black", linewidth=0.6)
        ax.set_xlim(-0.6, n - 0.4)
        ax.set_ylim(0, max(base_data) + 12)
#        ax.set_title(name, fontsize=11, fontweight="bold")
        ax.set_title(name, fontsize=11, fontweight="normal")
        ax.tick_params(labelbottom=False, labelleft=False)
        text = ax.text(0.03, 0.88, "Step: 0", transform=ax.transAxes, fontsize=9)

        states.append({
            "gen": gen_func(base_data),
            "bars": bars,
            "text": text,
            "steps": 0,
            "done": False,
        })

    # 6番目の枠にカラー凡例を表示
    legend_ax = axes_flat[5]
    legend_ax.axis("off")
    legend_items = [
        ("skyblue", "Unsorted (未整列)"),
        ("gold", "Comparing / Scanning (比較・走査)"),
        ("tomato", "Swapping / Writing (交換・書き込み)"),
        ("mediumpurple", "Pivot / Min Candidate (基準・最小候補)"),
        ("mediumseagreen", "Sorted / Fixed (確定済み)"),
    ]
    for idx, (col, label) in enumerate(legend_items):
        y = 0.78 - idx * 0.15
        legend_ax.add_patch(plt.Rectangle((0.08, y), 0.1, 0.08, color=col, ec="black"))
        legend_ax.text(0.22, y + 0.015, label, fontsize=10, va="bottom")
#    legend_ax.set_title("Color Legend", fontsize=11, fontweight="bold")
    legend_ax.set_title("Color Legend", fontsize=11, fontweight="normal")

    def frames_generator():
        """全アルゴリズムが完了するまでフレームを供給"""
        while not all(s["done"] for s in states):
            yield
        # 完了後に余韻として数フレーム維持
        for _ in range(10):
            yield

    def update(_):
        artists = []
        for s in states:
            if not s["done"]:
                try:
                    arr, colors, msg = next(s["gen"])
                    s["steps"] += 1
                    for bar, val, col in zip(s["bars"], arr, colors):
                        bar.set_height(val)
                        bar.set_color(col)
                    s["text"].set_text(f"Steps: {s['steps']} ({msg})")
                except StopIteration:
                    s["done"] = True
            artists.extend(s["bars"])
            artists.append(s["text"])
        return artists

    ani = animation.FuncAnimation(
        fig,
        update,
        frames=frames_generator,
        interval=interval,
        repeat=False,
        cache_frame_data=False
    )

#    plt.suptitle(f"Sorting Algorithms Comparison (N = {n})", fontsize=14, fontweight="bold")
    plt.suptitle(f"Sorting Algorithms Comparison (N = {n})", fontsize=14, fontweight="normal")
    plt.tight_layout()

    if save_gif:
        ani.save("sorting_comparison.gif", writer="pillow", fps=15)
        print("Saved: sorting_comparison.gif")

    plt.show()

if __name__ == "__main__":
    # save_gif=True にすると GIF として保存可能（要 pillow）
    run_all_sorts(n=20, interval=70, save_gif=False)
