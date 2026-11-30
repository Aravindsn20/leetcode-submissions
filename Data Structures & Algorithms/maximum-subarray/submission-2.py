class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # res = nums[0]
        # for i in range(len(nums)):
        #     currSum = 0
        #     for j in range(i, len(nums)):
        #         currSum += nums[j]
        #         res = max(res, currSum)
        # return res

        # wwe will have a loop, if curr sum is negative, then mark curr sum as 0, start from fresh
        currSum = 0
        res = nums[0]
        for i in range(len(nums)):
            if currSum < 0:
                currSum = 0
            currSum += nums[i]
            res = max(res, currSum)
        return res