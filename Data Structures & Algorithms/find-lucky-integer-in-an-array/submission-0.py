class Solution:
    def findLucky(self, arr: List[int]) -> int:
        hsh = {}
        for x in arr:
            hsh[x] = hsh.get(x, 0) + 1
        return max([x for x, y in hsh.items() if x == y] or [-1])



        