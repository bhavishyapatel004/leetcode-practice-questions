class Solution:
    def findMin(self, nums: list[int]) -> int:
        n=len(nums)
        l=0
        r=n-1
        mini=float("inf")

        while l<=r:
            mid=(l+r)//2
            if nums[mid]<=nums[r]:
                mini=min(mini,nums[mid])
                r=mid-1
            else:
                mini=min(mini,nums[r])
                l=mid+1
        return mini
        