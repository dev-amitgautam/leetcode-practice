class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        ds = {}

        for i in nums:
            ds[i] = ds.get(i, 0) + 1
        
        maxCount = 0
        maxNum = 0
        res = []
        
        for i in range(k):
            maxNum = max(ds, key=ds.get)
            del ds[maxNum]
            res.append(maxNum)

        return res


