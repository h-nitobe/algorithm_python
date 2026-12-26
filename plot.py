import random
import time
import math
import matplotlib.pyplot as plt

fig = plt.figure()
ax1 = fig.add_subplot(111)

plt.xlim(0,1)
plt.ylim(0,1)

plt.xlabel('x')
plt.ylabel('y')

plt.grid()

time1 = time.time()

n = 1_000
inside = 0
for _ in range(n):
    x = random.random()  # 0.0〜1.0 の乱数
    y = random.random()  # 0.0〜1.0 の乱数
    plt.plot(x,y,marker='.') ##追加        
    if x * x + y * y <= 1.0:  # 半径1の円の1/4の内側か判定
        inside += 1

plt.show()

print(4.0 * inside / n)

print(math.pi)
print("処理時間：", time.time()-time1)

