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

### V2 - Dynamic Programming (Bottom-Up)

- **Language:** Python3
- **Submission Status:** Accepted
- **Time Complexity:** O(m * n)
- **Space Complexity:** O(m * n)
- **LeetCode Stats:** Runtime 6 ms, Memory 19.3 MB

**Explanation:**

The DP table dp[i][j] stores whether the first i characters of s match the first j characters of p. The base case dp[0][0] = True means empty string matches empty pattern. The first row handles patterns like a* that can match an empty string by skipping the preceding character and the '*'. For each cell, if the current pattern character is a literal or '.', we inherit the diagonal state. If it's '*', we consider zero occurrences (skip two pattern chars) or one-or-more occurrences (if the preceding pattern char matches the current string char, we look up). The final answer is dp[m][n].

**Source Code:** [solutions/v2_solution.py](solutions/v2_solution.py)
<!-- LEETHUB:HISTORY_END -->

<!-- LEETHUB:COMPARISON_START -->
## Version Comparison

### Regular Expression Matching: Recursive Backtracking vs. Dynamic Programming

The solution evolved from a naive recursive backtracking approach (V1) to a bottom-up dynamic programming approach (V2). V1 explores all possible matches via recursion, leading to exponential time in the worst case. V2 builds a DP table to store subproblem results, achieving polynomial time at the cost of increased space usage.
- **What Changed:** Algorithm paradigm shifted from recursion with backtracking to iterative bottom-up DP.,Eliminated redundant recomputation by memoizing subproblems in a 2D table.,Handled '*' pattern cases by explicitly checking zero-occurrence and one-or-more-occurrence transitions in the DP table.,Added initialization for patterns that can match empty string (e.g., 'a*', 'a*b*').
- **Complexity Trade-off:** [object Object]
- **Concept Learned:** Dynamic programming can efficiently solve regular expression matching by breaking it into overlapping subproblems (whether s[:i] matches p[:j]). The DP state transition for '*' combines two choices: skip the 'x*' (zero occurrences) or consume a matching character and stay at the same pattern (one or more occurrences). This avoids the exponential blowup of naive recursion.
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
