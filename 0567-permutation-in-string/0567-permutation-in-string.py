class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1 = len(s1)
        n2 = len(s2)

        if n2 < n1:
            return False

        sortedS1 = "".join(sorted(s1))
        low = 0

        for high in range(n1, n2+1):
            if sortedS1 == "".join(sorted(s2[low: high])):
                return True
            low += 1
        return False
