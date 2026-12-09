<!-- LEETHUB:HEADER_START -->
# 1991. Find the Middle Index in Array

- **Difficulty:** Easy
- **Topics:** Array, Prefix Sum
- **Problem Link:** [LeetCode](https://leetcode.com/problems/find-the-middle-index-in-array)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

Given a 0-indexed integer array nums, find the leftmost middleIndex (i.e., the smallest amongst all the possible ones).

A middleIndex is an index where nums[0] + nums[1] + ... + nums[middleIndex-1] == nums[middleIndex+1] + nums[middleIndex+2] + ... + nums[nums.length-1].

If middleIndex == 0, the left side sum is considered to be 0. Similarly, if middleIndex == nums.length - 1, the right side sum is considered to be 0.

Return the leftmost middleIndex that satisfies the condition, or -1 if there is no such index.

 

Example 1:

Input: nums = [2,3,-1,8,4]
Output: 3
Explanation: The sum of the...
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - Prefix Sum / Running Sum

- **Language:** Python
- **Submission Status:** Accepted
- **Time Complexity:** O(n)
- **Space Complexity:** O(1)
- **LeetCode Stats:** Runtime 0 ms, Memory 12 MB

**Explanation:**

We calculate the total sum of the array. Then we walk through each index, keeping track of the sum of elements to the left (leftSum). For each index, the right sum is totalSum - leftSum - nums[i]. If leftSum equals rightSum, we have found the middle index and return it. If the loop finishes without a match, we return -1.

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
