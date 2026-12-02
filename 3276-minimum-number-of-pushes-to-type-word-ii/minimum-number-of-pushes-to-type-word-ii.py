class Solution:
    def minimumPushes(self, word: str) -> int:
        freq = {}

        for i in word:
            if i not in freq:
                freq[i] = 1
            else:
                freq[i]+=1

        arr= list(freq.values())
        arr.sort(reverse=True)
        ans = 0

        for i in range(len(arr)):
            push = (i//8)+1
            ans += arr[i]*push
        return ans
