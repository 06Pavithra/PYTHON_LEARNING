import heapq
from collections import Counter

class Solution(object):
    def reorganizeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        count = Counter(s)

        # If a character appears too many times, impossible
        if max(count.values()) > (len(s) + 1) // 2:
            return ""

        # Python has a min-heap, so use negative frequencies
        heap = [(-freq, char) for char, freq in count.items()]
        heapq.heapify(heap)

        result = []

        while len(heap) >= 2:
            freq1, char1 = heapq.heappop(heap)
            freq2, char2 = heapq.heappop(heap)

            result.append(char1)
            result.append(char2)

            freq1 += 1
            freq2 += 1

            if freq1 < 0:
                heapq.heappush(heap, (freq1, char1))

            if freq2 < 0:
                heapq.heappush(heap, (freq2, char2))

        # One character may remain
        if heap:
            freq, char = heapq.heappop(heap)

            if freq < -1:
                return ""

            result.append(char)

        return "".join(result)
