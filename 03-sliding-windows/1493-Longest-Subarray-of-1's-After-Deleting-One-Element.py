class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        zeroCount=0
        maximum=0
        left=0
        for i in range(len(nums)):
            if nums[i]==0:
                zeroCount+=1
            while zeroCount>1:
                if nums [left]==0:
                    zeroCount-=1
                left+=1
            maximum=max(maximum, i-left)
        return maximum
