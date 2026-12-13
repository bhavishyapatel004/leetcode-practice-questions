class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n=len(nums)
        maxi=nums[0]
        mini=nums[0]
        ans=nums[0]

        for i in range(1,n):
            if nums[i]<0:
                mini,maxi=maxi,mini

            maxi=max(nums[i],maxi*nums[i])
            mini=min(nums[i],mini*nums[i])

            ans=max(ans,maxi)

        return ans

        