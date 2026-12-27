#
#   FizzBuzzMod.py
#
#   Hiroaki Nitobe
#   2026/12/15
#

from functools import partial

# 減算ループによる剰余
def mod(n, d):
    while n >= d:
        n -= d
    return not n

# end=""に固定した関数を作る
p = partial(print, end="")    

for i in range(1, 101):
    fizz = mod(i, 3)
    buzz = mod(i, 5)
    if fizz:
        p('Fizz')
    if buzz:
        p('Buzz')
    if not (fizz or buzz):
        p(i) 
    p(' ')
