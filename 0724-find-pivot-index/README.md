<!-- LEETHUB:HEADER_START -->
# 724. Find Pivot Index

- **Difficulty:** Easy
- **Topics:** Array, Prefix Sum
- **Problem Link:** [LeetCode](https://leetcode.com/problems/find-pivot-index)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

Given an array of integers nums, calculate the pivot index of this array.

The pivot index is the index where the sum of all the numbers strictly to the left of the index is equal to the sum of all the numbers strictly to the index's right.

If the index is on the left edge of the array, then the left sum is 0 because there are no elements to the left. This also applies to the right edge of the array.

Return the leftmost pivot index. If no such index exists, return -1.

 

Example 1:

Input: nums = [1,7,3,6,5,6]
Output: 3
Explanation:
The pivot index is 3.
Left sum = nums[0] + nums[1] + nums[...
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - My approcah (ERROR TIME COMPLEXITY)

- **Language:** Python
- **Submission Status:** Manual Save
- **Time Complexity:** O(n^2)
- **Space Complexity:** O(1)

**Explanation:**

The code checks every index i from 0 to n-1. For each i, it computes the sum of elements before i (t1) and after i (t2) by iterating through the array with two separate loops. If t1 equals t2, i is a pivot index and is returned immediately. If no pivot is found after all indices are checked, the function returns -1.

**Source Code:** [solutions/v1_my_approcah_error_time_complexity.py](solutions/v1_my_approcah_error_time_complexity.py)

### V2 - Prefix Sum (Single Pass)

- **Language:** Python
- **Submission Status:** Accepted
- **Time Complexity:** O(n)
- **Space Complexity:** O(1)
- **LeetCode Stats:** Runtime 5 ms, Memory 13.1 MB

**Explanation:**

We calculate the total sum of all numbers. As we scan from left to right, we keep track of the sum of elements before the current index (left sum). The right sum is derived by subtracting the left sum and the current element from the total. If at any point the left and right sums are equal, the current index is the pivot. If the loop finishes without a match, we return -1.

**Source Code:** [solutions/v2_solution.py](solutions/v2_solution.py)
<!-- LEETHUB:HISTORY_END -->

<!-- LEETHUB:COMPARISON_START -->
## Version Comparison

### Find Pivot Index: From O(n^2) to O(n) with Prefix Sum

The initial solution used nested loops to compute left and right sums for each index, resulting in O(n^2) time. The optimized version precomputes the total sum and maintains a running left sum, allowing O(1) right sum calculation per index, reducing time to O(n) with constant space.
- **What Changed:** Replaced nested loops with a single pass using prefix sum technique. Instead of recalculating left and right sums from scratch for each index, we compute total sum once and update left sum incrementally. Right sum is derived as total - left - current element.
- **Complexity Trade-off:** Time complexity improved from O(n^2) to O(n). Space complexity remains O(1).
- **Concept Learned:** Prefix sum (or running sum) technique to avoid repeated summation. By maintaining a cumulative sum and using total sum, we can compute required sums in constant time per iteration.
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
