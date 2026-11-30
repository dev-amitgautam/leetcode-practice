class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        if len(p) > len(s):
            return []

        need = {}
        for ch in p:
            need[ch] = need.get(ch, 0) + 1

        window = {}
        n = len(p)
        res = []

        for high, ch in enumerate(s):
            window[ch] = window.get(ch, 0) + 1

            if high >= n:
                left = s[high - n]
                window[left] -= 1
                if window[left] == 0:
                    del window[left]

            if window == need:
                res.append(high - n + 1)

        return res