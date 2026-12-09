
class Solution(object):
    def productExceptSelf(self, nums):

        n = len(nums)

        prefix = [0] * n
        suffix = [0] * n
        result = [0] * n

        prefix[0] = 1
        suffix[n-1] = 1

        # Calculate prefix products
        for i in range(1, n):
            prefix[i] = prefix[i-1] * nums[i-1]

        # Calculate suffix products
        for i in range(n-2, -1, -1):
            suffix[i] = suffix[i+1] * nums[i+1]

        # Multiply prefix and suffix
        for i in range(n):
            result[i] = prefix[i] * suffix[i]

        return result
