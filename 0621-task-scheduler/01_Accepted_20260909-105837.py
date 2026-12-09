class Solution(object):
    def leastInterval(self, tasks, n):
        """
        :type tasks: List[str]
        :type n: int
        :rtype: int
        """
        count = {}

        # Count frequency of each task
        for task in tasks:
            count[task] = count.get(task, 0) + 1

        # Maximum frequency
        max_freq = max(count.values())

        # Number of tasks with maximum frequency
        max_count = sum(
            1 for freq in count.values()
            if freq == max_freq
        )

        # Calculate minimum intervals
        result = (max_freq - 1) * (n + 1) + max_count

        # Cannot be less than number of tasks
        return max(result, len(tasks))
