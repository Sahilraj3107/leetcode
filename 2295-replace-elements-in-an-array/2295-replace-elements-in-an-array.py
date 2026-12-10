class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mpp ={}
        n,m = len(nums), len(operations)

        for i in range(n):
            mpp[nums[i]]=i

        for j in range(m):
            idx = mpp.pop(operations[j][0])
            nums[idx] = operations[j][1]
            mpp[nums[idx]] =idx
            

        return nums    