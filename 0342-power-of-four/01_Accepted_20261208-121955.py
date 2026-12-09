class Solution(object):
    def isPowerOfFour(self, n):
        
       for x in range(32):
        if n == 4**x:
            return True
     
       return False
        