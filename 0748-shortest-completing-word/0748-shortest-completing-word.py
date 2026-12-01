from collections import Counter


class Solution(object):

    def shortestCompletingWord(self, licensePlate, words):
        """
        :type licensePlate: str
        :type words: List[str]
        :rtype: str
        """
        # Count only lowercase alphabetic characters in licensePlate
        target = Counter(c.lower() for c in licensePlate if c.isalpha())

        shortest_word = None

        for word in words:
            # Skip if this word isn't strictly shorter than our current best match
            if shortest_word is not None and len(word) >= len(shortest_word):
                continue

            # Check if the word contains at least the required count of every target letter
            word_counts = Counter(word)
            if all(word_counts[char] >= count for char, count in target.items()):
                shortest_word = word

        return shortest_word

        