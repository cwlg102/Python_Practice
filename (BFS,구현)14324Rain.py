import sys
from collections import deque
from itertools import chain
def bfs(arr, y, x, ref_num, visited):
    queue = deque()
    
    num = arr[y][x]
    Dy = [1, -1, 0, 0]
    Dx = [0, 0, 1, -1]
    visited[y][x] = 1 
    queue.append((y, x))
    no_flag = 0

    # print(y, x)
    while queue:    
        y, x = queue.popleft()
        for dy, dx in zip(Dy, Dx):
            ny = y + dy
            nx = x + dx
            if 0 <= ny < len(arr) and 0<= nx < len(arr[0]):
                pass 
            else:
                no_flag = 1
                continue

            if visited[ny][nx] == 1:
                continue

            if arr[ny][nx] >= ref_num:
                continue
            

            visited[ny][nx] = 1
            queue.append((ny, nx))

    
    if no_flag:
        return visited, 0
    else:
        
        fill = 0
        for i in range(len(visited)):
            for j in range(len(visited[0])):
                if visited[i][j] == 1:
                    fill += ref_num - arr[i][j]

        return visited, fill
    
tc = int(sys.stdin.readline().rstrip())

rc_list = []
rst_list = []

for _ in range(tc):
    r, c = map(int, sys.stdin.readline().rstrip().split())
    arr = []
    for i in range(r):
        arr.append(list(map(int, sys.stdin.readline().split())))
        
    max_val = max(chain.from_iterable(arr))
    min_val = min(chain.from_iterable(arr))
    # print(max_val, min_val)
    flag = 0
    visited_global = [[0] * len(arr[0]) for _ in range(len(arr))]
    rst = 0 
    for val in range(max_val, min_val-1, -1):
        
        
        visited = [[0] * len(arr[0]) for _ in range(len(arr))]
        for i in range(len(arr)):
            for j in range(len(arr[0])):
                visited = [[0] * len(arr[0]) for _ in range(len(arr))]
                if arr[i][j] < val and visited[i][j] == 0 and visited_global[i][j] == 0:
                    # print(val, i, j)
                    visited, fill = bfs(arr, i, j, val, visited)
                    if fill==0:
                        continue
                    else:
                    
                        rst += fill
                        for u in range(len(visited_global)):
                            for v in range(len(visited_global[0])):
                                if visited[u][v] == 1:
                                    visited_global[u][v] = 1
                    
                    # print(rst)
                    # print(fill)
                    # for v in visited:
                    #     print(v)
                    # print()
                    # for v in visited_global:
                    #     print(v)
                    # print(val)
        
        
    rst_list.append(rst)

for idx, rst in enumerate(rst_list):
    print("Case #%d:" %(idx+1), rst)

    