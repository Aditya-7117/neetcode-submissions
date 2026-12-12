class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)
        res = sum(weights)

        def canShip(cap):
            curCap = cap
            curDays = 1
            for w in weights:
                if curCap - w < 0:
                    curDays += 1
                    curCap = cap 
                curCap -= w
            return curDays <= days

        while l <= r:
            cap = (l + r) // 2
            if canShip(cap):
                res = min(cap, res)
                r = cap - 1
            else:
                l = cap + 1
        return res