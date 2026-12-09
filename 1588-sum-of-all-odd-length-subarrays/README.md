<!-- LEETHUB:HEADER_START -->
# 1588. Sum of All Odd Length Subarrays

- **Difficulty:** Easy
- **Topics:** Array, Math, Prefix Sum
- **Problem Link:** [LeetCode](https://leetcode.com/problems/sum-of-all-odd-length-subarrays)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

Given an array of positive integers arr, return the sum of all possible odd-length subarrays of arr.

A subarray is a contiguous subsequence of the array.

 

Example 1:

Input: arr = [1,4,2,5,3]
Output: 58
Explanation: The odd-length subarrays of arr and their sums are:
[1] = 1
[4] = 4
[2] = 2
[5] = 5
[3] = 3
[1,4,2] = 7
[4,2,5] = 11
[2,5,3] = 10
[1,4,2,5,3] = 15
If we add all these together we get 1 + 4 + 2 + 5 + 3 + 7 + 11 + 10 + 15 = 58

Example 2:

Input: arr = [1,2]
Output: 3
Explanation: There are only 2 subarrays of odd length, [1] and [2]. Their sum is 3.

Example 3:

Input: arr = [10...
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - Brute force approach

- **Language:** Python
- **Submission Status:** Manual Save
- **Time Complexity:** O(n^3)
- **Space Complexity:** O(n)

**Explanation:**

The solution iterates over every possible start index i and end index j to form each subarray. It checks if the subarray length is odd, and if so, it computes the sum of that subarray and adds it to a running total. This is done by creating a slice of the array for each subarray, which is straightforward but not the most efficient method.

**Source Code:** [solutions/v1_brute_force_approach.py](solutions/v1_brute_force_approach.py)

### V2 - Brute Force with Nested Loops and Slicing

- **Language:** Python
- **Submission Status:** Accepted
- **Time Complexity:** O(n^3)
- **Space Complexity:** O(1) auxiliary (or O(n) due to slicing)
- **LeetCode Stats:** Runtime 19 ms, Memory 12.2 MB

**Explanation:**

The solution iterates over all possible starting indices i. For each i, it considers ending indices j such that the subarray length (j-i) is odd. It then slices the array from i to j, computes the sum of that slice, and accumulates it. This directly implements the definition but recomputes sums from scratch for each subarray.

**Source Code:** [solutions/v2_solution.py](solutions/v2_solution.py)

### V3 - Prefix Sum with Nested Loops

- **Language:** Python
- **Submission Status:** Accepted
- **Time Complexity:** O(n^2)
- **Space Complexity:** O(n)
- **LeetCode Stats:** Runtime 5 ms, Memory 12.1 MB

**Explanation:**

The algorithm first constructs a prefix sum array where each element at index i stores the sum of arr[0] through arr[i]. This allows the sum of any subarray arr[i:j] to be computed in constant time using prefix[j-1] - prefix[i-1] (with special handling for i=0). Then, it iterates over all possible start indices i and end indices j such that the length j-i is odd (by stepping j by 2). For each such subarray, it adds its sum to a running total, which is finally returned.

**Source Code:** [solutions/v3_solution.py](solutions/v3_solution.py)
<!-- LEETHUB:HISTORY_END -->

<!-- LEETHUB:COMPARISON_START -->
## Version Comparison

### Sum of All Odd Length Subarrays

V2 optimizes the brute force approach by iterating only over odd-length subarrays using a step of 2 in the inner loop, eliminating the need for an explicit length check and reducing the number of subarrays processed by half. Both versions remain O(n^3) time and O(n) auxiliary space due to slicing, but V2 has a lower constant factor.
- **What Changed:** Inner loop changed from `for j in range(i+1, len(arr)+1)` with an if-check for odd length to `for j in range(i+1, len(arr)+1, 2)`, directly generating only odd-length subarrays. Removed the separate length calculation and condition. Variable renamed from `t` to `sub_sum`.
- **Complexity Trade-off:** Time complexity remains O(n^3) asymptotically, but the number of subarrays summed is halved (only odd lengths), so practical runtime improves by ~2x. Space complexity remains O(n) due to slicing in `sum(arr[i:j])`, but V2 creates one slice per subarray instead of two (V1 created slices for both `len` and `sum`).
- **Concept Learned:** Optimizing brute force by reducing the search space: using loop step to skip unnecessary iterations (even-length subarrays) and avoiding redundant computations (length check). Also highlights that slicing in Python creates new lists, impacting space complexity.

### Sum of All Odd Length Subarrays: Brute Force to Prefix Sum Optimization

The student improved the solution from a brute-force O(n^3) approach using array slicing to an O(n^2) approach using prefix sums. The new version precomputes prefix sums to calculate subarray sums in constant time, eliminating the innermost loop.
- **What Changed:** Replaced repeated summing of subarrays (via slicing and sum()) with a prefix sum array.,The nested loops now only iterate over start and end indices, and subarray sum is computed in O(1) using prefix differences.,Added explicit prefix array of length n.
- **Complexity Trade-off:** [object Object]
- **Concept Learned:** Prefix sum technique for reducing subarray sum queries from O(k) to O(1), trading space for time. This is a fundamental optimization for range sum queries.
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
