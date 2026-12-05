class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []
        for num in range(0, n+1):
            ones = 0
            while num:
                ones += 1 if num&1 else 0
                num = num>>1
            res.append(ones)
        return res