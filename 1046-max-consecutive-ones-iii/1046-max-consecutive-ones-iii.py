class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        low = 0
        res = 0
        zeroCount = 0

        for high in range(len(nums)):
            if nums[high] == 0:
                zeroCount += 1

            while zeroCount > k:
                if nums[low] == 0:
                    zeroCount -= 1
                
                low += 1

            res = max(res, high - low + 1)
        return res