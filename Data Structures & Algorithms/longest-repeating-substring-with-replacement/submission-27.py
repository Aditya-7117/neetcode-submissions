class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hashMap = defaultdict(int)
        l = 0
        maxF = 0

        for r in range(len(s)):
            hashMap[s[r]] += 1
            maxF = max(maxF, hashMap[s[r]])

            if (r - l + 1) - maxF > k:
                hashMap[s[l]] -= 1
                l += 1
        return  r - l + 1