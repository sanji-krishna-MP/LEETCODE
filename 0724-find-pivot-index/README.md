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

### V2 - Solution

- **Language:** Python
- **Submission Status:** Accepted
- **Time Complexity:** _Pending analysis_
- **Space Complexity:** _Pending analysis_
- **LeetCode Stats:** Runtime 5 ms, Memory 13.1 MB

**Explanation:**

_No AI explanation added yet._

**Source Code:** [solutions/v2_solution.py](solutions/v2_solution.py)
<!-- LEETHUB:HISTORY_END -->

<!-- LEETHUB:COMPARISON_START -->
## Version Comparison

| Version | Approach | Language | Time | Space | Status |
| --- | --- | --- | --- | --- | --- |
| V1 | My approcah (ERROR TIME COMPLEXITY) | Python | O(n^2) | O(1) | Manual Save |
| V2 | Solution | Python | - | - | Accepted |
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
