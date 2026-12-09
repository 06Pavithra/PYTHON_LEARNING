class Solution(object):
    def canJump(self, nums):
        maxreach=0
        for i in range(len(nums)):
            if i>maxreach:
                return False
            
            maxreach=max(maxreach,i+nums[i])
        if maxreach>=len(nums):
                return True
        return True
        
      
        