<!-- LEETHUB:HEADER_START -->
# 21. Merge Two Sorted Lists

- **Difficulty:** Easy
- **Topics:** Linked List, Recursion
- **Problem Link:** [LeetCode](https://leetcode.com/problems/merge-two-sorted-lists)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

You are given the heads of two sorted linked lists list1 and list2.

Merge the two lists into one sorted list. The merged list must contain all the original nodes, with their links rearranged so that the values are in non-decreasing order.

Return the head of the merged linked list.

 

Example 1:

Input: list1 = [1,2,4], list2 = [1,3,4]
Output: [1,1,2,3,4,4]

Example 2:

Input: list1 = [], list2 = []
Output: []

Example 3:

Input: list1 = [], list2 = [0]
Output: [0]

 

Constraints:

	The number of nodes in both lists is in the range [0, 50].

	-100 <= Node.val <= 100

	Both list1 and list2 a...
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - Iterative Two-Pointer Merge with Dummy Node

- **Language:** Python
- **Submission Status:** Accepted
- **Time Complexity:** O(n + m)
- **Space Complexity:** O(1)
- **LeetCode Stats:** Runtime 1 ms, Memory 12.2 MB

**Explanation:**

The algorithm creates a dummy head to avoid special‑case handling for the first node. It then walks through both lists simultaneously, always linking the smaller current node to the merged list and advancing that list's pointer. When one list is exhausted, the remainder of the other list is appended directly. Finally, the node after dummy is returned as the head of the merged sorted list.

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
