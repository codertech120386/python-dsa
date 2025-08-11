from typing import List


class Solution:
    @staticmethod
    def find_order_of_courses(numCourses: int, prerequisites: List[List[int]]):
        pre_map = {i: [] for i in range(numCourses)}
        result = []
        visited, cycle = set(), set()
        for course, prereq in prerequisites:
            pre_map[course].append(prereq)

        def dfs(c):
            if c in cycle:
                return False
            if c in visited:
                return True

            cycle.add(c)

            for pre in pre_map[c]:
                if not dfs(pre):
                    return False

            cycle.remove(c)
            visited.add(c)
            result.append(c)
            return True

        for course in range(numCourses):
            if not dfs(course):
                return []

        return result


# n, p = 2, [[1, 0]]
n, p = 4, [[1, 0], [2, 0], [3, 1], [3, 2]]
print(Solution.find_order_of_courses(n, p))
