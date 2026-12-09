class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        minProd = nums[0]
        maxProd = nums[0]
        ans = nums[0]

        for i in range(1, len(nums)):
            v1 = minProd * nums[i]
            v2 = maxProd * nums[i]
            minProd = min(nums[i], min(v1, v2))
            maxProd = max(nums[i], max(v1, v2))

            ans = max(ans, maxProd)
        return ans