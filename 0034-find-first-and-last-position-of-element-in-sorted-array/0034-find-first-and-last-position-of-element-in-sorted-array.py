class Solution:
    def lower_bound(self,nums,target):
        left = 0
        right = len(nums)-1
        ans = len(nums)
        while left <= right:
            mid = (left+right)//2
            if nums[mid]>=target:
                    ans = mid
                    right = mid-1
            else:
                left = mid+1
        return ans

      
    def upper_bound(self,nums,target):
        left = 0
        right = len(nums)-1
        ans = len(nums)
        while left <= right:
            mid = (left+right)//2
            if nums[mid]>target:
                    ans = mid
                    right = mid-1
            else:
                left = mid+1
        return ans

    def searchRange(self, nums: list[int], target: int) -> list[int]:
    
        a = self.lower_bound(nums,target)
        b = self.upper_bound(nums,target)

        if a == b:
            return [-1,-1]
        return [a,b-1]

