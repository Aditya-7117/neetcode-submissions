class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = defaultdict(int)
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            hashmap[n] += 1
        
        for num, count in hashmap.items():
            freq[count].append(num)

        res = []
        for i in range(len(freq) - 1, -1, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res