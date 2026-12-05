<!-- LEETHUB:HEADER_START -->
# 10. Regular Expression Matching

- **Difficulty:** Hard
- **Topics:** String, Dynamic Programming, Recursion
- **Problem Link:** [LeetCode](https://leetcode.com/problems/regular-expression-matching)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

Given an input string s and a pattern p, implement regular expression matching with support for '.' and '*' where:

	'.' Matches any single character.​​​​

	'*' Matches zero or more of the preceding element.

Return a boolean indicating whether the matching covers the entire input string (not partial).

 

Example 1:

Input: s = "aa", p = "a"
Output: false
Explanation: "a" does not match the entire string "aa".

Example 2:

Input: s = "aa", p = "a*"
Output: true
Explanation: '*' means zero or more of the preceding element, 'a'. Therefore, by repeating 'a' once, it becomes "aa".

Example 3:

In...
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - Recursive Backtracking

- **Language:** Python3
- **Submission Status:** Accepted
- **Time Complexity:** Exponential O(2^(n+m)) in worst case
- **Space Complexity:** O(n+m) due to recursion stack depth
- **LeetCode Stats:** Runtime 6623 ms, Memory 18.8 MB

**Explanation:**

The algorithm checks if the first characters match (or pattern has '.'). If the next pattern character is '*', it recursively tries two options: skip the '*' and its preceding character, or consume a matching character from the string and keep the pattern. If no '*', it simply consumes both first characters and recurses. Base case: empty pattern matches only empty string.

**Source Code:** [solutions/v1_solution.py](solutions/v1_solution.py)
<!-- LEETHUB:HISTORY_END -->

<!-- LEETHUB:COMPARISON_START -->
## Version Comparison

_Add another approach to compare solutions._
<!-- LEETHUB:COMPARISON_END -->

<!-- LEETHUB:NOTES_LEARNED_START -->
## What I Learned

_Add your personal learning notes here._
<!-- LEETHUB:NOTES_LEARNED_END -->

<!-- LEETHUB:NOTES_MISTAKES_START -->
## Mistakes and Observations

_Record edge cases, mistakes, and key observations here._
<!-- LEETHUB:NOTES_MISTAKES_END -->

<!-- LEETHUB:TAKEAWAY_START -->
## Final Takeaway

_Summarize key takeaways and follow-up ideas._
<!-- LEETHUB:TAKEAWAY_END -->
