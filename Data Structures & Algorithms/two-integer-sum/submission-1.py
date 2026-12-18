class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        k ={}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff not in k:
                k[nums[i]] = i
            else:
                return [k[diff],i]