#
#   プログラミング（２）
#   ーフィボナッチ数列２ー
#
#   app3_fib2.py
#
import time

time1 = time.time()

def fib2(n):
    mem = [0]*(n+1)
    def fib1(n):
        if (n == 1 or n == 2):
            return 1
        elif mem[n] != 0:
            return mem[n]
        else:
            mem[n] = fib1(n-1) + fib1(n-2)
            return mem[n]
    return fib1(n)

for i in range(1,31):
    print(i, fib2(i))

print("処理時間：", time.time() - time1)
