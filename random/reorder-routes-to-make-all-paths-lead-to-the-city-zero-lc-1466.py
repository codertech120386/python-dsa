from typing import List


class Solution:
    @staticmethod
    def reorder_routes_to_make_all_paths_lead_to_the_city_zero(n: int, connections: List[List[int]]) -> int:
        edges = {(a, b) for a, b in connections}
        neighbors = {city: [] for city in range(n)}
        visit = set()
        changes = 0

        for a, b in connections:
            neighbors[a].append(b)
            neighbors[b].append(a)

        def dfs(city):
            nonlocal edges, neighbors, visit, changes

            for neighbor in neighbors[city]:
                if neighbor in visit:
                    continue
                if (neighbor, city) not in edges:
                    changes += 1

                visit.add(neighbor)
                dfs(neighbor)

        visit.add(0)
        dfs(0)

        return changes


# n = [100, 4, 200, 1, 3, 2]
nums, conns = 5, [[1, 0], [1, 2], [3, 2], [3, 4]]
print(Solution.reorder_routes_to_make_all_paths_lead_to_the_city_zero(nums, conns))
