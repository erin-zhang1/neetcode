from collections import Counter
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        frequency = Counter()
        l = 0
        length = 0

        for r in range(len(s)):
            frequency[s[r]] += 1

            while (r - l + 1) - max(frequency.values()) > k:
                frequency[s[l]] -= 1
                l += 1

            length = max(length, r - l +1)
        return length

        