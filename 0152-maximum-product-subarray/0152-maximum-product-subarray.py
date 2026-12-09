class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        minProd = maxProd = ans = nums[0]

        for i in range(1, len(nums)):
            v1 = nums[i]
            v2 = maxProd * v1
            v3 = minProd * v1

            maxProd = max(v1, max(v2, v3))
            minProd = min(v1, min(v2, v3))

            ans = max(ans, maxProd)
        return ans