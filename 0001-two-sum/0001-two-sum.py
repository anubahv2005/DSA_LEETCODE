class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen={}
        for i,j in enumerate(nums):
            comp=target-j
            if comp in seen:
                return [seen[comp],i]
            seen[j]=i
        return []