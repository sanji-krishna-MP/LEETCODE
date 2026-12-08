<!-- LEETHUB:HEADER_START -->
# 1480. Running Sum of 1d Array

- **Difficulty:** Easy
- **Topics:** Array, Prefix Sum
- **Problem Link:** [LeetCode](https://leetcode.com/problems/running-sum-of-1d-array)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

Given an array nums. We define a running sum of an array as runningSum[i] = sum(nums[0]&hellip;nums[i]).

Return the running sum of nums.

 

Example 1:

Input: nums = [1,2,3,4]
Output: [1,3,6,10]
Explanation: Running sum is obtained as follows: [1, 1+2, 1+2+3, 1+2+3+4].

Example 2:

Input: nums = [1,1,1,1,1]
Output: [1,2,3,4,5]
Explanation: Running sum is obtained as follows: [1, 1+1, 1+1+1, 1+1+1+1, 1+1+1+1+1].

Example 3:

Input: nums = [3,1,2,10,1]
Output: [3,4,6,16,17]

 

Constraints:

	1 <= nums.length <= 1000

	-10^6 <= nums[i] <= 10^6
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - Prefix Sum (Iterative)

- **Language:** Python
- **Submission Status:** Accepted
- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
- **LeetCode Stats:** Runtime 1 ms, Memory 12.4 MB

**Explanation:**

The solution builds the running sum array by first setting the initial element equal to the first number. Then, for each subsequent index, it adds the current number to the previous running sum. This effectively computes the prefix sums in a single pass, storing each cumulative total in the result array.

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
