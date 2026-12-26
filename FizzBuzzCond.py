#
# FizzBuzzCond.py
#
# Written by Hiroaki Nitobe
# 2026/12/23
#
for n in range(1,20):
    print("FizzBuzz" if n % 15 == 0 else "Fizz" if n % 3 == 0 else "Buzz" if n % 5 == 0 else n)
