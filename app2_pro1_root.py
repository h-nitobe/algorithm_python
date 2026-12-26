#
#   巻末実習２　プログラミング（１）
#   ー平方根の近似計算ー
#
#   app2_root.py
#
#   改訂版　高等学校　情報Ⅰ
#   数研出版株式会社
#   ISBN978-4-410-82122-6
#
import time
import math

time1 = time.time()
num   = 2
diff  = 0.00001
root1 = 0
root2 = 0

while root2**2 < num:
    root1 = root2
    root2 += diff

time2 = time.time()

print("数値：",   num)
print("差分：",   diff)
print("経過１：", root1)
print("経過２：", root2)
print("平方根：", math.sqrt(num))
print("処理時間：", time2 - time1)
