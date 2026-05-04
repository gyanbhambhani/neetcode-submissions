class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        sP = 0

        for i in range(len(t)):
            if sP < len(s) and t[i] == s[sP]:
                sP +=1
        return sP == len(s)