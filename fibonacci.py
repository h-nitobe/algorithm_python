#
# Fibonacci sequence
#
# fibonacci.py
#
# Written by Hiroaki Nitobe
# 2026/12/23
#
a, b = 0, 1
print(0, a)
print(1, b)
for i in range(1,100):
    a, b = b, a + b
    print(i+1, b, b/a)
    
