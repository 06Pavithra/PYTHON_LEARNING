class Solution(object):
    def isPowerOfThree(self, n):
       for x in range(32):
        if n == 3**x:
            return True
     
       return False
        