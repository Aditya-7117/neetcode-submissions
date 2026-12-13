class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        res = 0
        charMap = defaultdict(int)
        maxf = 0

        for r in range(len(s)):
            charMap[s[r]] += 1
            maxf = max(maxf, charMap[s[r]])

            while (r - l + 1) - maxf > k:
                charMap[s[l]] -= 1
                l += 1
            res = max(r - l + 1, res)
        return res