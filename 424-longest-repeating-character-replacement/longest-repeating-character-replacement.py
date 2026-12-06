class Solution(object):
    def characterReplacement(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """

        low = 0
        arr = [0] * 256
        diff = 0
        maxChar = 0
        res = 0
        
        def find():
            return max(arr)

        for high in range(len(s)):
            idx = ord(s[high])
            arr[idx] += 1
            maxChar = max(maxChar, arr[idx])

            l = high - low + 1
            diff = l - maxChar

            while diff > k:
                idx = ord(s[low])
                arr[idx] -= 1
                maxChar = max(maxChar, arr[idx])
                low += 1

                l = high - low + 1
                diff = l - maxChar
            
            res = max(res, high - low + 1)
        return res
                





