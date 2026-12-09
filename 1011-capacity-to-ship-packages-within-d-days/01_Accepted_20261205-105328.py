class Solution(object):
    def shipWithinDays(self, weights, days):
        left = max(weights)
        right = sum(weights)

        while left < right:
            mid = (left + right) // 2
           

            d = 1
            total = 0

            for i in range(len(weights)):
                if total + weights[i] <= mid:
                    total += weights[i]
                else:
                    d += 1
                    total = weights[i]

            if d <= days:
                right = mid
            else:
                left = mid + 1

        return left