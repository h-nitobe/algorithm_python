#
#   Machinと高野喜久雄
#   pi_machin_takano.py
#
#

import time

def arctan_inv_fixed(d: int, unity: int) -> int:
    """
    固定小数点（unity = 10**(digits + guard)）を用いて
    arctan(1/d) * unity をマクローリン展開で計算する
    """
    d_sq = d * d
    term = unity // d
    total = term
    k = 3
    sign = -1
    
    while True:
        term //= d_sq
        if term == 0:
            break
        diff = term // k
        if diff == 0:
            break
        total += sign * diff
        sign = -sign
        k += 2
        
    return total

def pi_machin(digits: int) -> int:
    """Machin の公式: pi/4 = 4*arctan(1/5) - arctan(1/239)"""
    guard = 20
    unity = 10 ** (digits + guard)
    
    t1 = 4 * arctan_inv_fixed(5, unity)
    t2 = arctan_inv_fixed(239, unity)
    
    pi = 4 * (t1 - t2)
    return pi // (10 ** guard)

def pi_takano(digits: int) -> int:
    """高野喜久雄の公式: pi/4 = 12*arctan(1/49) + 32*arctan(1/57) - 5*arctan(1/239) + 12*arctan(1/110443)"""
    guard = 20
    unity = 10 ** (digits + guard)
    
    t1 = 12 * arctan_inv_fixed(49, unity)
    t2 = 32 * arctan_inv_fixed(57, unity)
    t3 = 5 * arctan_inv_fixed(239, unity)
    t4 = 12 * arctan_inv_fixed(110443, unity)
    
    pi = 4 * (t1 + t2 - t3 + t4)
    return pi // (10 ** guard)

def run_benchmark(digits: int = 10000, trials: int = 5):
    print(f"=== 目標桁数: {digits:,} 桁（{trials}回平均）===")
    
    # ウォームアップと一致確認
    res_m = pi_machin(digits)
    res_t = pi_takano(digits)
    assert res_m == res_t, "計算結果が一致しません！"
    
    # Machin ベンチマーク
    start = time.perf_counter()
    for _ in range(trials):
        pi_machin(digits)
    time_m = (time.perf_counter() - start) / trials * 1000

    # 高野喜久雄 ベンチマーク
    start = time.perf_counter()
    for _ in range(trials):
        pi_takano(digits)
    time_t = (time.perf_counter() - start) / trials * 1000

    print(f"Machin の公式     : {time_m:8.3f} ms")
    print(f"高野喜久雄の公式  : {time_t:8.3f} ms")
    print(f"速度比 (Takano/Machin): {time_t / time_m:.2f} 倍\n")

if __name__ == "__main__":
    run_benchmark(digits=1000, trials=20)
    run_benchmark(digits=10000, trials=5)
