from itertools import permutations
graph = [
    [0, 10, 15, 20],
    [5, 0, 9, 10],
    [6, 13, 0, 12],
    [8, 8, 9, 0]
]
n = len(graph)
def calculate_cost(path):
    cost = 0
    for i in range(len(path) - 1):
        cost += graph[path[i]][path[i + 1]]
    cost += graph[path[-1]][path[0]]
    return cost
cities = list(range(n))
min_cost = float('inf')
best_path = []
for perm in permutations(cities[1:]):
    current_path = [0] + list(perm)
    cost = calculate_cost(current_path)
    if cost < min_cost:
        min_cost = cost
        best_path = current_path
best_path_1_based = [x + 1 for x in best_path]
best_path_1_based.append(best_path_1_based[0])
print(f"Path: {' -> '.join(map(str, best_path_1_based))}")
print(f"Cost of travelling is: {min_cost}")