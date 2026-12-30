class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        mapST = {}
        mapTS = {}

        for i in range(len(s)):

            if s[i] in mapST:
                if mapST[s[i]] != t[i]:
                    return False

            if t[i] in mapTS:
                if mapTS[t[i]] != s[i]:
                    return False

            mapST[s[i]] = t[i]
            mapTS[t[i]] = s[i]

        return True