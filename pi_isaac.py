#
#   ニュートン（Isaac Newton）による円周率の級数展開公式
#   pi_isaac.py
#
#   π=((3*root(3))/4)+24*(1/12-1/(5*2^5)-1/(28*2^7)-・・・)
#

from decimal import Decimal, getcontext
import math

def newton_pi_high_precision(digits: int = 50) -> Decimal:
    # 途中の丸め誤差を防ぐため、目標桁数より多めに計算精度を確保
    getcontext().prec = digits + 10

    # 1項あたり約1.2桁進むため、必要な項数を余裕をもって設定
    n_terms = int(digits / 1.2) + 10

    sqrt3 = Decimal(3).sqrt()
    series_sum = Decimal(1) / Decimal(12)

    for k in range(1, n_terms):
        numerator = Decimal(math.comb(2 * k - 2, k - 1))
        denominator = Decimal(k * (2 * k + 3)) * (Decimal(2) ** (4 * k + 1))
        series_sum -= numerator / denominator

    pi_val = (Decimal(3) * sqrt3) / Decimal(4) + Decimal(24) * series_sum

    # 最後に指定桁数へ丸める（整数部1桁 + 小数点以下digits桁にするため +1）
    getcontext().prec = digits + 1
    return +pi_val

def save_pi_formatted(pi_str: str, filename: str, line_width: int = 100):
    integer_part, fractional_part = pi_str.split(".")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"{integer_part}.\n")
        for i in range(0, len(fractional_part), line_width):
            f.write(fractional_part[i : i + line_width] + "\n")

if __name__ == "__main__":
    # 小数点以下1000桁まで計算して出力
    pi_val = newton_pi_high_precision(1000)
    save_pi_formatted(str(pi_val), "pi_newton_1000.txt", line_width=100)
    print("pi_newton_1000.txt に出力しました。")
