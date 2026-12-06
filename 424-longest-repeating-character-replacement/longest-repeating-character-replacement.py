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
            arr[ord(s[high])] = arr[ord(s[high])] + 1

            maxChar = find()
            l = high - low + 1
            diff = l - maxChar

            while diff > k:
                arr[ord(s[low])] = arr[ord(s[low])] - 1
                low += 1

                l = high - low + 1
                maxChar = find()
                diff = l - maxChar
            
            res = max(res, high - low + 1)
        return res
                





