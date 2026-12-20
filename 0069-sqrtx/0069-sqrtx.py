class Solution:
    def mySqrt(self, x: int) -> int:
        l = 1
        r = x
        ans= 0
        while l<=r:
            mid = (l+r)//2
            midSqu = mid*mid
            if  midSqu>x:
                r = mid-1
            else:
                ans = mid
                l= l+1
        return ans