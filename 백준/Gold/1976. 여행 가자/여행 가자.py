#여행 가자

import sys

input = sys.stdin.readline

def find(x):
    if link[x] == x:
        return x
    else:
        link[x] = find(link[x])
        return link[x]

def unite(x,y):
    x,y = find(x), find(y)
    if x!=y:
        link[y] = x

N = int(input())
M = int(input())
link = [i for i in range(N)]

for i in range(N):
    linked_cities = list(map(int, input().split(" ")))
    for j in range(N):
        if linked_cities[j] == 1:
            unite(i,j)

plan = list(map(int, input().split(" ")))

init = find(plan[0]-1)

answer = "YES"
for i in plan[1:]:
    if init != find(link[i-1]):
        answer = "NO"
        break

print(answer)