class Solution(object):
    def searchRange(self, nums, target):
        def firstoccur():

            left=0
            right=len(nums)-1
            ans =-1
            while(left<=right):
                mid=(left+right)//2
                if(nums[mid]<target):
                    left=mid+1
                elif(nums[mid]>target):
                    right=mid-1
                elif(nums[mid]==target):
                    ans = mid
                    right=mid-1
            return ans
        def lastoccur():

            left=0
            right=len(nums)-1
            ans =-1
            while(left<=right):
                mid=(left+right)//2
                if(nums[mid]<target):
                    left=mid+1
                elif(nums[mid]>target):
                    right=mid-1
                elif(nums[mid]==target):
                    ans = mid
                    left=mid+1
            return ans
        return firstoccur(),lastoccur()
                         