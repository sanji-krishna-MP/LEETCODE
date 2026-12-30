<!-- LEETHUB:HEADER_START -->
# 11. Container With Most Water

- **Difficulty:** Medium
- **Topics:** Array, Two Pointers, Greedy
- **Problem Link:** [LeetCode](https://leetcode.com/problems/container-with-most-water)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return the maximum amount of water a container can store.

Notice that you may not slant the container.

 

Example 1:

Input: height = [1,8,6,2,5,4,8,3,7]
Output: 49
Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area of water (blue section) the container can contain...
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - Two Pointers (Greedy)

- **Language:** Python
- **Submission Status:** Accepted
- **Time Complexity:** O(n)
- **Space Complexity:** O(1)
- **LeetCode Stats:** Runtime 137 ms, Memory 20.5 MB

**Explanation:**

The algorithm starts with the widest container (leftmost and rightmost lines). At each step, it calculates the area and updates the maximum. Then it moves the pointer pointing to the shorter line inward because moving the taller line cannot increase the area (the height is limited by the shorter line). This greedy choice ensures we explore all potential larger areas efficiently.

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
