class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: bool
        """

        # Create graph
        graph = [[] for _ in range(numCourses)]

        # Count prerequisites for each course
        indegree = [0] * numCourses

        # Build the graph
        for course, pre in prerequisites:
            graph[pre].append(course)
            indegree[course] += 1

        # Courses with no prerequisites
        queue = []

        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        # Process courses
        completed = 0

        while queue:
            course = queue.pop(0)
            completed += 1

            for next_course in graph[course]:
                indegree[next_course] -= 1

                if indegree[next_course] == 0:
                    queue.append(next_course)

        # If all courses are completed, no cycle exists
        return completed == numCourses