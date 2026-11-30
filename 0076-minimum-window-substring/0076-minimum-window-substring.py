class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        
        if s == t:
            return s

        low = 0
        res = float('inf')
        need = {}
        window = {}
        best_len = float('inf')
        best_start = 0

        for ch in t:
            need[ch] = need.get(ch, 0) + 1

        def valid():
            return all(window.get(k, 0) >= v for k, v in need.items())

        for high in range(len(s)):
            window[s[high]] = window.get(s[high], 0) + 1

            while valid():
                if high - low + 1 < best_len:
                    best_len = high - low + 1
                    best_start = low
                
                window[s[low]] -= 1
                if window[s[low]] == 0:
                    del window[s[low]]
                low += 1

        return "" if best_len == float('inf') else s[best_start:best_start + best_len]
