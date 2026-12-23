class Solution:
    def compress(self, chars: list[str]) -> int:
        result=[]
        i=0
        while i < len(chars):
            count=1

            while i+1 < len (chars) and chars[i+1]==chars[i]:
                count+=1
                i+=1
              
            result.append(chars[i])
            if count>1 : 
                result.extend(list (str(count)))  
            i+=1  
        chars[:] = result  
        return len(result)
