import sys
input = sys.stdin.readline

n = int(input())
distance = list(map(int, input().split()))
costs = list(map(int, input().split()))

m = len(distance)

total_distance = sum(distance)
min_cost = costs[0] * total_distance
acc_cost = 0
for i in range(m):
    total_distance -= distance[i]
    acc_cost += distance[i] * costs[i]
    new_cost = acc_cost + (total_distance * costs[i+1])
    min_cost = min(min_cost, new_cost)
    
print(min_cost)