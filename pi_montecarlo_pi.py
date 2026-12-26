#
#   montecarlo_pi.py
#

import random
import time
import math

def montecarlo_pi(n: int = 1_000_000) -> float:
    inside = 0
    for _ in range(n):
        x = random.random()  # 0.0〜1.0 の乱数
        y = random.random()  # 0.0〜1.0 の乱数
        if x * x + y * y <= 1.0:  # 半径1の円の1/4の内側か判定
            inside += 1
    return 4.0 * inside / n

time1 = time.time()

print(montecarlo_pi(1_000_000))

print(math.pi)

print("処理時間：", time.time()-time1)
