class Solution(object):
    def findOrder(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: List[int]
        """

        # Adjacency list
        graph = [[] for _ in range(numCourses)]

        # Indegree of each course
        indegree = [0] * numCourses

        # Build graph
        for course, prerequisite in prerequisites:
            graph[prerequisite].append(course)
            indegree[course] += 1

        # Courses with no prerequisites
        queue = []

        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        order = []

        # BFS
        while queue:
            course = queue.pop(0)
            order.append(course)

            for next_course in graph[course]:
                indegree[next_course] -= 1

                if indegree[next_course] == 0:
                    queue.append(next_course)

        # Cycle exists
        if len(order) != numCourses:
            return []

        return order