#
#   pi.py
#
#
#

import math
import sys
import time
from pathlib import Path

# 4300桁以上の出力にも対応できるよう文字列変換の桁数制限を解除
sys.set_int_max_str_digits(0)

# ==========================================
# 1. 各アルゴリズムの実装
# ==========================================

def calc_pi_newton(digits: int) -> str:
    guard = 10
    total_digits = digits + guard
    scale = 10 ** total_digits

    # 3 * sqrt(3) / 4 = sqrt(27) / 4 を整数演算で計算
    sqrt27_scaled = math.isqrt(27 * (10 ** (2 * total_digits)))
    first_part = sqrt27_scaled // 4

    # 級数部: 1/12 - sum_{k=1..} C(2k-2, k-1) / (k * (2k + 3) * 2^(4k + 1))
    # 漸化式: C(2k, k) = C(2k-2, k-1) * 2 * (2k - 1) / k
    series_sum = scale // 12
    comb_val = 1
    k = 1

    while True:
        den = k * (2 * k + 3) * (1 << (4 * k + 1))
        term = (comb_val * scale) // den
        if term == 0:
            break
        series_sum -= term
        comb_val = (comb_val * 2 * (2 * k - 1)) // k
        k += 1

    pi_scaled = first_part + 24 * series_sum
    pi_str = str(pi_scaled // (10 ** guard))
    return f"{pi_str[0]}.{pi_str[1:]}"


def calc_pi_machin(digits: int) -> str:
    guard = 10
    scale = 10 ** (digits + guard)

    def arccot(x: int) -> int:
        total = 0
        term = scale // x
        x_sq = x * x
        k = 1
        sign = 1
        while term > 0:
            total += sign * (term // k)
            term //= x_sq
            k += 2
            sign = -sign
        return total

    pi_scaled = 16 * arccot(5) - 4 * arccot(239)
    pi_str = str(pi_scaled // (10 ** guard))
    return f"{pi_str[0]}.{pi_str[1:]}"


def calc_pi_ramanujan(digits: int) -> str:
    guard = 10
    total_digits = digits + guard
    scale = 10 ** total_digits

    term = 1103 * scale
    total = term
    k = 1
    c4 = 396 ** 4

    while True:
        num = (4 * k - 3) * (4 * k - 2) * (4 * k - 1) * (4 * k)
        den = (k ** 4) * c4
        base_term = (term // (1103 + 26390 * (k - 1))) * num // den
        if base_term == 0:
            break
        term = base_term * (1103 + 26390 * k)
        total += term
        k += 1

    sqrt2_scaled = math.isqrt(2 * (10 ** (2 * total_digits)))
    pi_scaled = (9801 * (scale ** 3)) // (2 * sqrt2_scaled * total)
    pi_str = str(pi_scaled // (10 ** guard))
    return f"{pi_str[0]}.{pi_str[1:]}"


def calc_pi_chudnovsky(digits: int) -> str:
    guard = 10
    total_digits = digits + guard
    scale = 10 ** total_digits

    A = 13591409
    B = 545140134
    C = 640320
    C3_OVER_24 = (C ** 3) // 24

    base_term = scale
    total = A * base_term
    k = 1

    while True:
        num = -(6 * k - 5) * (2 * k - 1) * (6 * k - 1)
        den = (k ** 3) * C3_OVER_24
        base_term = (base_term * num) // den
        if base_term == 0:
            break
        total += base_term * (A + B * k)
        k += 1

    sqrt10005_scaled = math.isqrt(10005 * (10 ** (2 * total_digits)))
    pi_scaled = (426880 * sqrt10005_scaled * scale) // total
    pi_str = str(pi_scaled // (10 ** guard))
    return f"{pi_str[0]}.{pi_str[1:]}"


def calc_pi_agm(digits: int) -> str:
    guard = 20
    total_digits = digits + guard
    scale = 10 ** total_digits

    a = scale
    b = math.isqrt(2 * (scale ** 2)) // 2
    t = scale // 4
    p = 1

    while a - b > 1:
        a_next = (a + b) // 2
        b_next = math.isqrt(a * b)
        diff = a - a_next
        t -= p * (diff * diff) // scale
        p *= 2
        a = a_next
        b = b_next

    pi_scaled = ((a + b) ** 2) // (4 * t)
    pi_str = str(pi_scaled // (10 ** guard))
    return f"{pi_str[0]}.{pi_str[1:]}"


# ==========================================
# 2. 共通ユーティリティ（ファイル出力・照合）
# ==========================================

def save_pi_formatted(pi_str: str, filepath: str, cols: int = 100):
    integer_part, decimal_part = pi_str.split(".")
    lines = [f"{integer_part}."]
    for i in range(0, len(decimal_part), cols):
        lines.append(decimal_part[i : i + cols])
    Path(filepath).write_text("\n".join(lines) + "\n", encoding="utf-8")


def check_pi_with_file(result: str, ref_filepath: str) -> str:
    path = Path(ref_filepath)
    if not path.exists():
        return f"照合スキップ（'{ref_filepath}' 未作成）"

    expected = "".join(path.read_text(encoding="utf-8").split())
    target_len = min(len(result), len(expected))

    if result[:target_len] == expected[:target_len]:
        return f"完全一致！（小数点以下 {target_len - 2} 桁）"

    for i, (a, b) in enumerate(zip(result[:target_len], expected[:target_len])):
        if a != b:
            return f"不一致（{i - 1}桁目: 計算={a}, 正解={b}）"
    return "判定不能"


# ==========================================
# 3. 一括ベンチマーク＆ファイル出力・照合
# ==========================================

if __name__ == "__main__":
    DIGITS = 10000
    REF_FILE = "pi_10000.txt"

    algorithms = [
        ("ニュートンの公式", calc_pi_newton, f"newton_pi_{DIGITS}.txt"),
        ("マチンの公式", calc_pi_machin, f"machin_pi_{DIGITS}.txt"),
        ("AGM法（ガウス＝ルジャンドル）", calc_pi_agm, f"agm_pi_{DIGITS}.txt"),
        ("ラマヌジャンの公式", calc_pi_ramanujan, f"ramanujan_pi_{DIGITS}.txt"),
        ("チャドノフスキー級数", calc_pi_chudnovsky, f"chudnovsky_pi_{DIGITS}.txt"),
    ]

    print(f"=== 円周率 小数点以下 {DIGITS} 桁 計算・検証 ===\n")

    for name, func, out_file in algorithms:
        start = time.perf_counter()
        pi_result = func(DIGITS)
        elapsed = time.perf_counter() - start

        save_pi_formatted(pi_result, out_file, cols=100)
        status = check_pi_with_file(pi_result, REF_FILE)

        print(f"■ {name}")
        print(f"  時間: {elapsed * 1000:8.3f} ms ({elapsed:.6f} 秒)")
        print(f"  照合: {status}")
        print(f"  出力: {out_file}\n")
