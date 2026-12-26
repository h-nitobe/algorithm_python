#
#   Machinと高野喜久雄（gmpy2 + Binary Splitting）
#   pi_machin_takano_2.py
#
#
import math
import time
import gmpy2
from gmpy2 import mpz

def bs_arctan_gmp(a: int, b: int, d_sq: mpz):
    """
    gmpy2.mpz を用いた Binary Splitting
    sum_{k=a}^{b-1} (-1)^k / ((2k+1) * d^(2k)) = T / (B * D)
    """
    if b - a == 1:
        b_val = mpz(2 * a + 1)
        d_val = mpz(1) if a == 0 else d_sq
        t_val = mpz(1) if (a & 1) == 0 else mpz(-1)
        return b_val, d_val, t_val

    m = (a + b) >> 1
    b1, d1, t1 = bs_arctan_gmp(a, m, d_sq)
    b2, d2, t2 = bs_arctan_gmp(m, b, d_sq)

    b_res = b1 * b2
    d_res = d1 * d2
    t_res = t1 * b2 * d2 + t2 * b1
    return b_res, d_res, t_res

def arctan_inv_gmp(d: int, unity: mpz, digits: int) -> mpz:
    n_terms = int((digits + 30) / (2 * math.log10(d))) + 2
    d_mpz = mpz(d)
    b_res, d_res, t_res = bs_arctan_gmp(0, n_terms, d_mpz * d_mpz)
    # // は GMP の高速な整数除算（Newton-Raphson / FFTベース）を呼ぶ
    return (t_res * unity) // (d_mpz * b_res * d_res)

def pi_machin_gmp(digits: int) -> mpz:
    guard = 30
    unity = mpz(10) ** (digits + guard)
    t1 = 4 * arctan_inv_gmp(5, unity, digits)
    t2 = arctan_inv_gmp(239, unity, digits)
    return (4 * (t1 - t2)) // (mpz(10) ** guard)

def pi_takano_gmp(digits: int) -> mpz:
    guard = 30
    unity = mpz(10) ** (digits + guard)
    t1 = 12 * arctan_inv_gmp(49, unity, digits)
    t2 = 32 * arctan_inv_gmp(57, unity, digits)
    t3 = 5 * arctan_inv_gmp(239, unity, digits)
    t4 = 12 * arctan_inv_gmp(110443, unity, digits)
    return (4 * (t1 + t2 - t3 + t4)) // (mpz(10) ** guard)

def run_gmp_benchmark(digits: int, trials: int = 3):
    print(f"=== [gmpy2] 目標桁数: {digits:,} 桁（{trials}回平均）===")

    # ウォームアップと完全一致の検証
    res_m = pi_machin_gmp(digits)
    res_t = pi_takano_gmp(digits)
    assert res_m == res_t, "計算結果が一致しません！"

    # Machin 計測
    start = time.perf_counter()
    for _ in range(trials):
        pi_machin_gmp(digits)
    time_m = (time.perf_counter() - start) / trials

    # 高野喜久雄 計測
    start = time.perf_counter()
    for _ in range(trials):
        pi_takano_gmp(digits)
    time_t = (time.perf_counter() - start) / trials

    print(f"Machin の公式     : {time_m:8.4f} 秒")
    print(f"高野喜久雄の公式  : {time_t:8.4f} 秒")
    print(f"速度比 (Takano/Machin): {time_t / time_m:.2f} 倍 (高野公式が {time_m / time_t:.2f} 倍高速)\n")

if __name__ == "__main__":
    print(f"gmpy2 version: {gmpy2.version()} / GMP: {gmpy2.mp_version()}\n")
    for d, tr in [(1_000_000, 3), (5_000_000, 2), (10_000_000, 1)]:
        run_gmp_benchmark(digits=d, trials=tr)
