class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        counts=[]
        for i in range(len(arr)):
            if arr[i] not in arr[:i]:
        
             
            
                counts.append(arr.count(arr[i]))
        return len(counts)==len(set(counts))    
