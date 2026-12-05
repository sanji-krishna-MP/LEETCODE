<!-- LEETHUB:HEADER_START -->
# 584. Find Customer Referee

- **Difficulty:** Easy
- **Topics:** Database
- **Problem Link:** [LeetCode](https://leetcode.com/problems/find-customer-referee)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

Table: Customer

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| id          | int     |
| name        | varchar |
| referee_id  | int     |
+-------------+---------+
In SQL, id is the primary key column for this table.
Each row of this table indicates the id of a customer, their name, and the id of the customer who referred them.

 

Find the names of the customer that are either:

	referred by any customer with id != 2.

	not referred by any customer.

Return the result table in any order.

The result format is in the following example.

 

Example 1:

Input:...
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - Simple Filtering

- **Language:** MySQL
- **Submission Status:** Accepted
- **Time Complexity:** O(N)
- **Space Complexity:** O(1)
- **LeetCode Stats:** Runtime 442 ms, Memory 0B

**Explanation:**

The solution directly selects customer names from the Customer table where the referee_id is either not equal to 2 or is NULL (indicating no referee). This matches the problem requirement to find all customers who were not referred by the customer with id = 2. The query uses a simple WHERE clause with an OR condition to handle both cases in a single pass.

**Source Code:** [solutions/v1_solution.sql](solutions/v1_solution.sql)
<!-- LEETHUB:HISTORY_END -->

<!-- LEETHUB:COMPARISON_START -->
## Version Comparison

_Add another approach to compare solutions._
<!-- LEETHUB:COMPARISON_END -->

<!-- LEETHUB:NOTES_LEARNED_START -->
## What I Learned

Tried by my own but one mistake made
<!-- LEETHUB:NOTES_LEARNED_END -->

<!-- LEETHUB:NOTES_MISTAKES_START -->
## Mistakes and Observations

**Mistakes Made:**
The mistake is for null we need to mention "is null" in where clause 
but i mentioned like ( referee_id = null )

**Important Observations:**
We need to treate null not normally..
<!-- LEETHUB:NOTES_MISTAKES_END -->

<!-- LEETHUB:TAKEAWAY_START -->
## Final Takeaway

_Summarize key takeaways and follow-up ideas._
<!-- LEETHUB:TAKEAWAY_END -->
