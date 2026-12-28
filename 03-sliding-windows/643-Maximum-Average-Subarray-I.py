class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        total=sum(nums[:k])
        maximumSum=total
        for i in range (k,len(nums)):
            total=total-nums[i-k]+ nums[i]

            if total > maximumSum:
                maximumSum=total
        return maximumSum/k
