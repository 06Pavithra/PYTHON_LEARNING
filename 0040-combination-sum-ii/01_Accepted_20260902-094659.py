class Solution(object):

    def combinationSum2(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """

        result = []
        candidates.sort()

        def backtrack(start, target, current):
            # Target reached
            if target == 0:
                result.append(current[:])
                return

            for i in range(start, len(candidates)):

                # Skip duplicates at the same level
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                # Since array is sorted
                if candidates[i] > target:
                    break

                current.append(candidates[i])

                # i + 1 means each number can be used only once
                backtrack(i + 1, target - candidates[i], current)

                # Backtrack
                current.pop()

        backtrack(0, target, [])

        return result