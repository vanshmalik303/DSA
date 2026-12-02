class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        if k>len(s):
            return False
        freq = {}

        for i in s:
            if i not in freq:
                freq[i]=1
            else:
                freq[i]+=1

        arr = list(freq.values())
        arr.sort()

        odd =0
        for i in range(len(arr)):
            if arr[i]%2==1:

                odd+=1
        return odd<=k