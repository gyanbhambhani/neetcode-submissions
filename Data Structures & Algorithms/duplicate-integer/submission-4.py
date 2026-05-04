class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # initialize hash
        # enumerate through hash and dump each element in the array 
        # in the hash only if one doesnt exist already
        # break the for loop if while adding in, you notice a duplicate. return true
        # return false if you reach the end of the array and all nmbs are in the hash.

        hsh = set()

        for i in nums:
            if i not in hsh:
                hsh.add(i)
            else:
                return True
        return False

        