#
#   コラッツ予想
#   Collatz Conjecture
#
#   collatz.py
#

import matplotlib.pyplot as plt
import matplotlib_fontja  # noqa: F401

def collatz_sequence(n: int) -> list[int]:
    """n から 1 に到達するまでの数列を返す（ビット演算版）"""
    if n < 1:
        raise ValueError("正の整数を指定してください")
    seq = [n]
    while n > 1:
        if n & 1:  # 奇数判定 (n % 2 == 1)
            n = (n << 1) + n + 1  # 3n + 1
        else:
            n >>= 1  # n // 2
        seq.append(n)
    return seq


# 1. 代表的な値 (n = 27) の軌道と統計
target = 27
seq_27 = collatz_sequence(target)
print(
    f"n={target}: ステップ数 = {len(seq_27) - 1}, 最大値 = {max(seq_27)}"
)  # 111ステップ, 最大9232

# 2. グラフ化（左：n=27の値の推移、右：1〜1000のステップ数分布）
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))

# 左図：n = 27 の軌道
ax1.plot(seq_27, marker="o", markersize=3, linewidth=1.2, color="#1f77b4")
ax1.set_title(f"コラッツの軌道 (n = {target})")
ax1.set_xlabel("Step")
ax1.set_ylabel("Value")
ax1.grid(True, linestyle="--", alpha=0.5)

# 右図：1〜1000 の到達ステップ数散布図
nums = range(1, 1001)
steps = [len(collatz_sequence(i)) - 1 for i in nums]
ax2.scatter(nums, steps, s=6, alpha=0.6, color="#ff7f0e")
ax2.set_title("1に到達するための手順(n = 1 to 1000)")
ax2.set_xlabel("開始番号 (n)")
ax2.set_ylabel("完全停止時間 (Steps)")
ax2.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()
