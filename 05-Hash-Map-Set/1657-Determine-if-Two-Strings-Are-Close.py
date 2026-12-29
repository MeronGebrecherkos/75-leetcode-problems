class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:

        if set(word1) != set(word2):
            return False

        count1 = []
        count2 = []

        for char in set(word1):
            count1.append(word1.count(char))

        for char in set(word2):
            count2.append(word2.count(char))

        return sorted(count1) == sorted(count2)
