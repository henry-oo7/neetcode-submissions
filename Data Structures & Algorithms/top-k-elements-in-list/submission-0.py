class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        outcome = []
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 0
        buckets = [[] for _ in range(len(nums))]

        for key in freq:
            buckets[freq[key]].append(key)
        
        for bucket in reversed(buckets):
            for item in bucket:
                outcome.append(item)
                if len(outcome) == k:
                    return outcome

