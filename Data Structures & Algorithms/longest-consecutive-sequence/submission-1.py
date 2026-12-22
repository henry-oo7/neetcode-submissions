class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        highest = 0
        n = set(nums)
        if nums:
            highest += 1
            for i in range(len(nums)):
                if nums[i] - 1 not in n:
                    h = nums[i]
                    count = 1
                    while True:
                        if h + 1 in n:
                            h +=1
                            count +=1
                        else:
                            if count > highest:
                                highest = count
                            break
        return highest
