class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = defaultdict(int)
        res =[]
        for n in nums:
            hashMap[n] += 1
        
        freq = [[] for i in range(len(nums) + 1)]
        
        for n, c in hashMap.items():
            freq[c].append(n)

        for i in range(len(freq) - 1, -1, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res

        
