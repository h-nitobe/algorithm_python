#
# FizzBuzzParity.py
#
# Written by Hiroaki Nitobe
# 2026/12/22
#

p=lambda x:x.bit_count()&1
print(*[i if p(c:=i%15)else("Buzz","Fizz")[p(c&5)]if c else"FizzBuzz"for i in range(1,101)])

print(1,2,3)
print(*[1,2,3])                   # iterable unpacking（イテラブルの展開）構文
print(*[i for i in range(1,4)])   # iterable unpacking（イテラブルの展開）構文

#p = lambda x: x.bit_count() & 1
#
#for i in range(1, 101):
#  c = i % 15
#  print(i if p(c) else ("Fizz" * (p(c & 5) or not c) + "Buzz" * (not p(c & 5))), end=" ")

#def parity4(x):
#    x &= 0xf
#    x ^= x >> 2
#    x ^= x >> 1
#    x &= 1
#    return x
#
#c = 1
#for i in range(1,101):
#    if parity4(c):
#        print(i, end='')
#    else:
#        if parity4(c & 5) or c == 0:
#            print("Fizz", end='')
#        if not parity4(c & 5):
#            print("Buzz", end='')
#    c = c + 1 if c < 14 else 0
#    print(' ', end='')
