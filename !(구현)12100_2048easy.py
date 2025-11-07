import sys
sys.setrecursionlimit(10**6)
import os 
n = int(sys.stdin.readline().rstrip())
arr = []
for _ in range(n):
    arr.append(list(map(int, sys.stdin.readline().rstrip().split())))

def arr_move(arr, direction):
    # 0 위 1 왼 2 아래 3 오른
    if direction == 0:
        # calculate sum
        for j in range(len(arr[0])):
            
            previous_i = 0
            previous_j = 0
            for i in range(len(arr)):
                now_num = arr[i][j]
                if i == 0:
                    previous_num = arr[i][j]
                    previous_i = i 
                    previous_j = j
                    continue
                if now_num == 0:
                    continue
                
                if previous_num == now_num:
                    new_num = previous_num + now_num
                    arr[previous_i][previous_j] = new_num
                    arr[i][j] = 0
                    previous_num = 0
                else:
                    previous_num = arr[i][j]
                    previous_i = i 
                    previous_j = j
        # bottom check
        for j in range(len(arr[0])):
            for i in range(len(arr)):
                if arr[i][j] == 0:
                    bottom_i = i
                    break
            else:
                continue
            
            tmp = []
            for i in range(bottom_i, len(arr)):
                if arr[i][j] != 0:
                    tmp.append(arr[i][j])
                    arr[i][j] = 0
            for i, tmp in enumerate(tmp):
                arr[i + bottom_i][j] = tmp
    elif direction == 1:
        # calculate sum
        for i in range(len(arr)):
            
            previous_i = 0
            previous_j = 0
            for j in range(len(arr[0])):
                now_num = arr[i][j]
                if j == 0:
                    previous_num = arr[i][j]
                    previous_i = i 
                    previous_j = j
                    continue
                if now_num == 0:
                    continue
                
                if previous_num == now_num:
                    new_num = previous_num + now_num
                    arr[previous_i][previous_j] = new_num
                    arr[i][j] = 0
                    previous_num = 0
                else:
                    previous_num = arr[i][j]
                    previous_i = i 
                    previous_j = j
        # bottom check
        for i in range(len(arr)):
            for j in range(len(arr[0])):
                if arr[i][j] == 0:
                    bottom_j = j
                    break
            else:
                continue
            
            tmp = []
            for j in range(bottom_j, len(arr[0])):
                if arr[i][j] != 0:
                    tmp.append(arr[i][j])
                    arr[i][j] = 0
            for j, tmp in enumerate(tmp):
                arr[i][j+bottom_j] = tmp          
    elif direction == 2:
        # calculate sum
        for j in range(len(arr[0])):
            
            previous_i = 0
            previous_j = 0
            for i in range(len(arr)-1, -1, -1):
                now_num = arr[i][j]
                if i == len(arr)-1:
                    previous_num = arr[i][j]
                    previous_i = i 
                    previous_j = j
                    continue
                if now_num == 0:
                    continue
                
                if previous_num == now_num:
                    new_num = previous_num + now_num
                    arr[previous_i][previous_j] = new_num
                    arr[i][j] = 0
                    previous_num = 0
                else:
                    previous_num = arr[i][j]
                    previous_i = i 
                    previous_j = j
        # bottom check
        for j in range(len(arr[0])):
            for i in range(len(arr)-1, -1, -1):
                if arr[i][j] == 0:
                    bottom_i = i
                    break
            else:
                continue
            
            tmp = []
            for i in range(bottom_i, -1, -1):
                if arr[i][j] != 0:
                    tmp.append(arr[i][j])
                    arr[i][j] = 0
            for i, tmp in enumerate(tmp):
                arr[-1*i+bottom_i][j] = tmp

    elif direction == 3:
        # calculate sum
        for i in range(len(arr)):
            
            previous_i = 0
            previous_j = 0
            for j in range(len(arr[0])-1, -1, -1):
                now_num = arr[i][j]
                if j == len(arr[0])-1:
                    previous_num = arr[i][j]
                    previous_i = i 
                    previous_j = j
                    continue
                if now_num == 0:
                    continue
                
                if previous_num == now_num:
                    new_num = previous_num + now_num
                    arr[previous_i][previous_j] = new_num
                    arr[i][j] = 0
                    previous_num = 0
                else:
                    previous_num = arr[i][j]
                    previous_i = i 
                    previous_j = j
        # bottom check
        for i in range(len(arr)):
            for j in range(len(arr[0])-1, -1, -1):
                if arr[i][j] == 0:
                    bottom_j = j
                    break
            else:
                continue
            
            tmp = []
            for j in range(bottom_j, -1, -1):
                if arr[i][j] != 0:
                    tmp.append(arr[i][j])
                    arr[i][j] = 0
            for j, tmp in enumerate(tmp):
                arr[i][j*(-1) + bottom_j] = tmp
                
        
        
    return arr

# move_list = [0, 1, 2, 3]
# for move in move_list:
#     arr = arr_move(arr, move)

#     for a in arr:
#         print(a)
#     print()
import copy

max_value = 0

def dfs(arr, cnt):
    global max_value
    if cnt > 5:
        return
    
    max_value = max(max(map(max, arr)), max_value)
    
    # max_value = max(max(map(max, arr)), max_value)

    # print(max(map(max, arr)))
    move_list = [0, 1, 2, 3]
    
    for m in move_list:
        arr_before = copy.deepcopy(arr)
        arr = arr_move(arr, m)
        dfs(arr, cnt+1)
        
        arr = copy.deepcopy(arr_before)


dfs(arr, 0)
print(max_value)