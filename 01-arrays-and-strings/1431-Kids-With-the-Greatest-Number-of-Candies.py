class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        triplet1= float ('inf')
        triplet2= float ('inf')
        for i in nums:
            if i<=triplet1:
                triplet1=i
            elif i<=triplet2:
                triplet2=i
            else:
                return True   
        return False 
