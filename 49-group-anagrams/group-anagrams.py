class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        ds = {}

        for s in strs:
            sortedStr = ''.join(sorted(s))

            if sortedStr in ds:
                ds[sortedStr].append(s)
            else:
                ds[sortedStr] = [s]
        return ds.values() 
        