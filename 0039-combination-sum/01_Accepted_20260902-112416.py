class Solution(object):
    def combinationSum(self, candidates, target):
        result = []

        def backtrack(start, target, current):
            
            # Target reached
            if target == 0:
                result.append(current[:])
                return

            # Target exceeded
            if target < 0:
                return

            for i in range(start, len(candidates)):

                # Choose
                current.append(candidates[i])

                # Explore
                # Use i again because repetition is allowed
                backtrack(i, target - candidates[i], current)

                # Undo (backtrack)
                current.pop()

        backtrack(0, target, [])

        return result