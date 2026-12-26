#
#   プログラミング（２）
#   ーフィボナッチ数列１ー
#
#   app3_fib1.py
#
import time

time1 = time.time()

def fib(n):
    if (n == 1 or n == 2):
        return 1
    else:
        return fib(n-1) + fib(n-2)

for i in range(1,31):
    print(i, fib(i))

print("処理時間：", time.time() - time1)

