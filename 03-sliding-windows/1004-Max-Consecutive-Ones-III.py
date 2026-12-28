class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left=0
        zeroCount=0
        maxLen=0
        for i in range(len(nums)):
            if nums[i]==0:
                zeroCount+=1
            
            while zeroCount>k:
                if nums[left]==0:
                    zeroCount-=1
                left+=1
            maxLen=max(maxLen,i-left +1)

        return maxLen
