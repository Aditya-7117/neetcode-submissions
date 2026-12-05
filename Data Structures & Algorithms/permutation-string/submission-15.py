class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        
        l = 0
        windowSet = defaultdict(int)
        s1Set = defaultdict(int)
        for c in s1:
            s1Set[c] += 1
        
        for r in range(len(s2)):
            windowSet[s2[r]] += 1

            while r - l + 1 > len(s1):
                windowSet[s2[l]] -= 1
                if windowSet[s2[l]] == 0:
                    del windowSet[s2[l]]
                l += 1

            if r - l + 1 == len(s1):
                if windowSet == s1Set:
                    return True
        return False