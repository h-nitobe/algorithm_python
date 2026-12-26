#
#   diff.py
#
#
#

import sys
import difflib

def simple_diff(file1, file2):
    with open(file1, encoding="utf-8") as f1, open(file2, encoding="utf-8") as f2:
        lines1 = f1.readlines()
        lines2 = f2.readlines()

    # unified_diff で diff -u 相当の差分を生成
    diff = difflib.unified_diff(
        lines1, lines2,
        fromfile=file1,
        tofile=file2
    )
    sys.stdout.writelines(diff)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python diff.py <file1> <file2>")
        sys.exit(1)
    simple_diff(sys.argv[1], sys.argv[2])
