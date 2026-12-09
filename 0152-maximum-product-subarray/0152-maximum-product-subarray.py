class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        minProd = maxProd = ans = nums[0]

        for i in range(1, len(nums)):
            v1 = maxProd * nums[i]
            v2 = minProd * nums[i]

            maxProd = max(nums[i], max(v1, v2))
            minProd = min(nums[i], min(v1, v2))

            ans = max(ans, maxProd)
        return ans