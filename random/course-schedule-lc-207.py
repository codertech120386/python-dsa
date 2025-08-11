from typing import List


class Solution:
    def course_schedule(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        pre_requisite_map = {i: [] for i in range(numCourses)}
        for course, prerequisite in prerequisites:
            pre_requisite_map[course].append(prerequisite)

        visit_set = set()

        def dfs(crs):
            if crs in visit_set:
                return False
            if len(pre_requisite_map[crs]) == 0:
                return True

            visit_set.add(crs)
            for pre_requisite in pre_requisite_map[crs]:
                if not dfs(pre_requisite):
                    return False

            visit_set.remove(crs)
            pre_requisite_map[crs] = []

            return True

        for c in range(numCourses):
            if not dfs(c):
                return False

        return True


solution = Solution()
nCourses, pre_req = 4, [[2, 0], [1, 0], [3, 1], [3, 2], [1, 3]]
print(solution.course_schedule(nCourses, pre_req))
