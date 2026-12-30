class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        left=0
        right=len(nums)-1

        while left<right:
            sum1=nums[left]+nums[right]
            if sum1==target:
                return [left+1,right+1]
            elif sum1>target:
                right-=1
            elif sum1<target:
                left+=1
        