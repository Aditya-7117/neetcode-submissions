class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "": return ""

        charMap = defaultdict(int)
        windowMap = defaultdict(int)

        for c in t:
            charMap[c] += 1

        have, need = 0, len(charMap)
        l = 0
        res, resLen = [-1, -1], float('inf')
        
        for r in range(len(s)):
            windowMap[s[r]] += 1
            if s[r] in charMap and windowMap[s[r]] == charMap[s[r]]:
                have += 1

            while have == need:
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1

                windowMap[s[l]] -= 1
                if s[l] in charMap and windowMap[s[l]] < charMap[s[l]]:
                    have -= 1
                l += 1
        l, r = res
        return s[l : r + 1] if resLen != float("inf") else ""