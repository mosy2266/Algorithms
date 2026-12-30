import sys
input = sys.stdin.readline

n = int(input())
distance = list(map(int, input().split()))
costs = list(map(int, input().split()))

cost = 0
cur_cost = costs[0]
min_cost = min(costs)

for i in range(n-1):
    cost += cur_cost * distance[i]
    next_cost = i+1

    if i == n-1: break

    if costs[next_cost] < cur_cost and cur_cost != min_cost:
            cur_cost = costs[next_cost]

print(cost)
