<!-- LEETHUB:HEADER_START -->
# 25. Reverse Nodes in k-Group

- **Difficulty:** Hard
- **Topics:** Linked List, Recursion
- **Problem Link:** [LeetCode](https://leetcode.com/problems/reverse-nodes-in-k-group)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

Given the head of a linked list, reverse the nodes of the list k at a time, and return the modified list.

k is a positive integer and is less than or equal to the length of the linked list. If the number of nodes is not a multiple of k then left-out nodes, in the end, should remain as it is.

You may not alter the values in the list's nodes, only nodes themselves may be changed.

 

Example 1:

Input: head = [1,2,3,4,5], k = 2
Output: [2,1,4,3,5]

Example 2:

Input: head = [1,2,3,4,5], k = 3
Output: [3,2,1,4,5]

 

Constraints:

	The number of nodes in the list is n.

	1 <= k <= n <= 5000

	0...
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - Iterative Group Reversal with Dummy Node

- **Language:** Python
- **Submission Status:** Accepted
- **Time Complexity:** O(n)
- **Space Complexity:** O(1)
- **LeetCode Stats:** Runtime 2 ms, Memory 13.8 MB

**Explanation:**

The solution processes the linked list in chunks of size k. For each chunk, it first verifies there are k nodes remaining using a helper (getKth). It then reverses the chunk in-place by iteratively flipping pointers, starting with the node after the chunk as the initial 'prev'. After reversal, it reconnects the reversed chunk to the previous part of the list and advances the group pointer to the tail of the reversed chunk. This repeats until fewer than k nodes remain, which are left as-is.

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
