class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()

        if len(pattern) != len(words):
            return False

        mp = {}

        for i in range(len(pattern)):
            if pattern[i] in mp:
                if mp[pattern[i]] != words[i]:
                    return False
            else:
                if words[i] in mp.values():
                    return False

                mp[pattern[i]] = words[i]

        return True