from typing import List


class Solution:
    @staticmethod
    def course_schedule(numCourses: int, prerequisites: List[List[int]]) -> bool:
        pre_reqs_map = {i: [] for i in range(numCourses)}
        visit_set = set()

        for course, prerequisite in prerequisites:
            pre_reqs_map[course].append(prerequisite)

        def dfs(course):
            if course in visit_set:
                return False
            if not pre_reqs_map[course]:
                return True
            visit_set.add(course)
            for pre in pre_reqs_map[course]:
                if not dfs(pre):
                    return False
            visit_set.remove(course)
            pre_reqs_map[course] = []
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False

        return True


# n = [2, 3, 1, 1, 4]
courses = 2
pre_reqs = [[1, 0], [0, 1]]
print(Solution.course_schedule(courses, pre_reqs))
