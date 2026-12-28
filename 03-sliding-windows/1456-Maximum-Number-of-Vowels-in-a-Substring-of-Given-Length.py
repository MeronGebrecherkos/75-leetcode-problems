class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        count = 0
        window = s[:k]
        vowels = "aeiou"
        maximum = 0

        for i in window:
            if i in vowels:
                count += 1

        maximum = count

        for i in range(k, len(s)):
            if s[i-k] in vowels:
                count -= 1

            if s[i] in vowels:
                count += 1

            maximum = max(maximum, count)

        return maximum
