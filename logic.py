#
#   logic.py
#

print("or  x y z")
for x in (0, 1):
    for y in (0, 1):
        print("   ",x, y, x | y)
        
print("and x y z")
for x in (0, 1):
    for y in (0, 1):
        print("   ",x, y, x & y)
        
print("xor x y z")
for x in (0, 1):
    for y in (0, 1):
        print("   ",x, y, x ^ y)
        
