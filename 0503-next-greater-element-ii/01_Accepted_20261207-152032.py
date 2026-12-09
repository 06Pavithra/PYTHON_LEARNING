class Solution(object):
    def nextGreaterElements(self, nums):
        a =[]
        for i in range (len(nums)):
            found = False
            for j in range (1,len(nums)):
                
               
                index=(i+j)%len(nums)
                if nums[index]>nums[i]:
                    a.append(nums[index])
                    found = True
                    break

            if not found:
                a.append(-1)
        return a


        