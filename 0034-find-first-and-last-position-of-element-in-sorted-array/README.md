<!-- LEETHUB:HEADER_START -->
# 34. Find First and Last Position of Element in Sorted Array

- **Difficulty:** Medium
- **Topics:** Array, Binary Search
- **Problem Link:** [LeetCode](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

Given an array of integers nums sorted in non-decreasing order, find the starting and ending position of a given target value.

If target is not found in the array, return [-1, -1].

You must write an algorithm with O(log n) runtime complexity.

 

Example 1:

Input: nums = [5,7,7,8,8,10], target = 8
Output: [3,4]
Example 2:

Input: nums = [5,7,7,8,8,10], target = 6
Output: [-1,-1]
Example 3:

Input: nums = [], target = 0
Output: [-1,-1]

 

Constraints:

	0 <= nums.length <= 105

	-109 <= nums[i] <= 109

	nums is a non-decreasing array.

	-109 <= target <= 109
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - OPTIMISED VERSION

- **Language:** Python
- **Submission Status:** Manual Save
- **Time Complexity:** O(log n)
- **Space Complexity:** O(1)

**Explanation:**

The solution finds the first position of the target using a lower-bound binary search (first index where value >= target). Then it finds the upper bound (first index where value > target) with another binary search. If the target exists, the range is from the lower bound to upper bound minus one. If the target is not found, it returns [-1, -1].

**Source Code:** [solutions/v1_optimised_version.py](solutions/v1_optimised_version.py)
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
