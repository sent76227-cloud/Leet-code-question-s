class Solution:
    def getHours(self,piles,mid):
        ans = 0
        for p in piles:
             ans+=((p+mid-1)//mid)
        return ans    



    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l = 1
        r = max(piles)
        k = r
       
        while l<=r:
            mid = (l+r)//2
            if self.getHours(piles,mid) > h:
                l = mid+1
            else:
                k = mid
                r = mid-1
        return k