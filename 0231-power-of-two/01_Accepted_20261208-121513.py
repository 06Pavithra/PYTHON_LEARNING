class Solution(object):
    def isPowerOfTwo(self, n):
       for x in range(32):
        if n == 2**x:
            return True
       
       return False
        