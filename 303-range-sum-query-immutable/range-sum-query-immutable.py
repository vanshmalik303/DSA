class NumArray:

    def __init__(self, nums: list[int]):
        self.prefix = [0]

        for i in range(len(nums)):
            self.prefix.append(self.prefix[i] + nums[i])

    def sumRange(self, left, right):
        return self.prefix[right + 1] - self.prefix[left]

    


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)