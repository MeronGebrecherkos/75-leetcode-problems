class Solution:
    def maxArea(self, height: list[int]) -> int:
        i=0
        j=len(height)-1
        area=0
     
        while i<j:
            currentArea= min (height[i], height[j])* (j-i)
            if currentArea>area:
                area=currentArea

            if height[i]< height[j]:
                i+=1
            else:
                j-=1
        return area
