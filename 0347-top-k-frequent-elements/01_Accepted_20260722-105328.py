class Solution(object):
    def topKFrequent(self, nums, k):
      
        # Step 1: Count frequency of each number
        frequency = {}

        for num in nums:
            frequency[num] = frequency.get(num, 0) + 1

        # Step 2: Create buckets
        buckets = [[] for _ in range(len(nums) + 1)]

        for num, freq in frequency.items():
            buckets[freq].append(num)

        # Step 3: Collect k most frequent elements
        result = []

        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                result.append(num)

                if len(result) == k:
                    return result
