class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        low = 0
        res = 0

        for high in range(len(s)):
            while s[high] in seen:
                seen[s[low]] = seen[s[low]] - 1

                if seen[s[low]] == 0:
                    del seen[s[low]]
                low += 1
            
            seen[s[high]] = seen.get(s[high], 0) + 1
            res = max(res, high - low + 1)

        return res