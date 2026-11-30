class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = {}

        for idx, num in enumerate(nums):
            res[num] = idx
        for idx, num in enumerate(nums):
            total = target - num
            if total in res and res[total] != idx:
                return [idx,res[total]]
        return []