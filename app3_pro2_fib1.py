#
#   巻末実習３　プログラミング（２）
#   ーフィボナッチ数列ー　１
#
#   app3_fib1.py
#
#   改訂版　高等学校　情報Ⅰ
#   数研出版株式会社
#   ISBN978-4-410-82122-6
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

