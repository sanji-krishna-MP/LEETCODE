from collections import Counter

class Solution(object):
    def findSubstring(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: List[int]
        """
        if not s or not words:
            return []
        
        word_len = len(words[0])
        num_words = len(words)
        total_len = word_len * num_words
        word_count = Counter(words)
        result = []
        
        # Loop over all possible starting offsets (0 to word_len - 1)
        for i in range(word_len):
            left = i
            right = i
            current_count = Counter()
            words_used = 0
            
            # Slide the right pointer in steps of word_len
            while right + word_len <= len(s):
                word = s[right:right + word_len]
                right += word_len
                
                if word in word_count:
                    current_count[word] += 1
                    words_used += 1
                    
                    # If a word appears more times than allowed, shrink from the left
                    while current_count[word] > word_count[word]:
                        left_word = s[left:left + word_len]
                        current_count[left_word] -= 1
                        words_used -= 1
                        left += word_len
                    
                    # If the window contains all required words, record the start index
                    if words_used == num_words:
                        result.append(left)
                else:
                    # Invalid word encountered; reset the window completely
                    current_count.clear()
                    words_used = 0
                    left = right
                    
        return result
