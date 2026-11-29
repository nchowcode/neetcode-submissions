from collections import deque, defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # [a,b], "a" requires "b"
        # n total numCourses
        # 0 to n sequential courses

        # we need some sort of mapping for cycle detection
        # if no cycle that blocks us, then true, else false

        # unlocked courses c0 : [c1, c2]
        mapping = defaultdict(list)
        indegree = [0] * numCourses 

        for prereq, course in prerequisites:
            mapping[prereq].append(course)
            indegree[course] += 1

        # print(mapping)
        # print(indegree)

        queue = deque()

        completedCourses = 0

        for i in range(len(indegree)):
            if indegree[i] == 0:
                queue.append(i)
                
        
        # should first contain courses that require 0 prereqs
        # print(queue)


        while queue:
            course = queue.popleft()
            completedCourses += 1
            # now what courses does this unlock?
            unlocked = mapping[course] # -> list type
            for unlocked_course in unlocked:
                indegree[unlocked_course] -= 1
                if indegree[unlocked_course] == 0:
                    queue.append(unlocked_course)
                

        
        return completedCourses == numCourses

