#
#   巻末実習３　プログラミング（３）
#   ー数列の並べかえー
#
#   app4_pro3_sort.py
#
#   改訂版　高等学校　情報Ⅰ
#   数研出版株式会社
#   ISBN978-4-410-82122-6
#

arr = [4,2,6,8,1,0,9,3,5,7] # 配列
#tmp = 0                     # 退避変数

#   整列前
k = 0
while k <= len(arr)-1:
    print(arr[k], end=" ")
    k += 1

#   整列
i = 0
j = len(arr)-1
while j >= 1:
    while i <= j-1:
        if arr[i] > arr[i+1]:
#            tmp = arr[i]
#            arr[i] = arr[i+1]
#            arr[i+1] = tmp
            arr[i],arr[i+1] = arr[i+1],arr[i]
        i += 1
    i = 0
    j = j - 1

print() #   改行

#   整列後
k = 0
while k <= len(arr)-1:
    print(arr[k], end=" ")
    k += 1

