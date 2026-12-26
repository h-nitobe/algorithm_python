#
# Kaprekar's constant 4
#
# kaprekar.py
#

import itertools


def kaprekar_step(digits):
  asc = int("".join(sorted(digits)))
  desc = int("".join(sorted(digits, reverse=True)))
  return desc - asc


for comb in itertools.combinations_with_replacement("0123456789", 4):
# ゾロ目（0000〜9999）はスキップ
#  if len(set(comb)) == 1:
#    continue

  curr = "".join(comb)
  path = [curr]  # 変化の履歴を記録するリスト
  seen = set()

  while curr not in seen:
    seen.add(curr)
    diff = kaprekar_step(curr)
    curr = f"{diff:04d}"
    path.append(curr)

  # 1パターンごとに変化の道のりを印字（最後の重複分は除外して表示）
  print(f"{''.join(comb)} : {' -> '.join(path[:-1])} (回数: {len(path)-2}回)")
