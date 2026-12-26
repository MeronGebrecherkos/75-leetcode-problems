class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        count = 0
        last = -1

        for i in range(len(s)):
            for j in range(len(t)):
                if s[i] == t[j] and j > last:
                    count += 1
                    last = j
                    break

        return count == len(s)
