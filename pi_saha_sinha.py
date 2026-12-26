#
#   サハ＝シンハの公式
#   Π = ∑ (1/(n+λ)-4/(2*n+1))*pochhammer((2*n+1)^2/(4*(n+λ))-n,n-1)/n!
#   
#   pi_saha_sinha.py
#

import math
import time
from decimal import Decimal, getcontext

# 100桁の精度を出すため余裕を持って140桁に設定
getcontext().prec = 140

# 1. チュドノフスキーの公式（漸化式による高速実装）
def calc_pi_chudnovsky(terms):
    C = Decimal(426880) * Decimal(10005).sqrt()
    M = Decimal(1)
    L = Decimal(13591409)
    X = Decimal(1)
    K = Decimal(6)
    S = L
    for i in range(1, terms):
        M = (K**3 - 16 * K) * M // Decimal(i**3)
        L += 545140134
        X *= -262537412640768000
        S += Decimal(M * L) / X
        K += 12
    return C / S

# 2. ラマヌジャンの公式
def calc_pi_ramanujan(terms):
    factor = Decimal(2) * Decimal(2).sqrt() / Decimal(9801)
    S = Decimal(0)
    for k in range(terms):
        num = Decimal(math.factorial(4 * k)) * Decimal(1103 + 26390 * k)
        den = (Decimal(math.factorial(k)) ** 4) * (Decimal(396) ** (4 * k))
        S += num / den
    return Decimal(1) / (factor * S)

# 3. サハ＝シンハの公式（2024年）
def calc_pi_saha_sinha(lam, terms):
    lam = Decimal(lam)
    pi_est = Decimal(4)
    for n in range(1, terms + 1):
        n_dec = Decimal(n)
        x = (Decimal(2 * n + 1) ** 2) / (Decimal(4) * (n_dec + lam)) - n_dec
        poch = Decimal(1)
        for k in range(n - 1):
            poch *= (x + Decimal(k))
        coeff = Decimal(1) / (n_dec + lam) - Decimal(4) / Decimal(2 * n + 1)
        fact = Decimal(math.factorial(n))
        pi_est += (coeff * poch) / fact
    return pi_est
# 基準値（チュドノフスキー15項で約210桁の真値）
pi_true = calc_pi_chudnovsky(15)

tests = [
    ("Chudnovsky (8項)", lambda: calc_pi_chudnovsky(8)),
    ("Ramanujan (13項)", lambda: calc_pi_ramanujan(13)),
    ("Saha-Sinha λ=100 (100項)", lambda: calc_pi_saha_sinha(100, 100)),
]

for name, func in tests:
    t0 = time.perf_counter()
    res = func()
    elapsed_ms = (time.perf_counter() - t0) * 1000
    err = abs(res - pi_true)
    print(f"{name:<26} | 時間: {elapsed_ms:6.3f} ms | 誤差: {err:.2e}")
