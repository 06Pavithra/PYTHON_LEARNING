class Solution(object):
    def minEatingSpeed(self, piles, h):
       left = 1
       right =max(piles)
       while(left<right):

        mid=(left+right)//2
        
        k = 0
        for i in range(len(piles)):

            k += (piles[i] + mid - 1) // mid

        if k <= h:
            
            right=mid
        else:
            left=mid+1
       return left
