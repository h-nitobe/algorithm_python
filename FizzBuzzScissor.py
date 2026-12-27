#
#   Scissor FizzBuzz
#   FizzBuzzScissor.py
#
#   Written by Hiroaki Nitobe
#   2026/12/23
#

print(*['FizzBuzz'[i%3 and 4:i%5 and 4 or 8] or i for i in range(1, 101)]) 

