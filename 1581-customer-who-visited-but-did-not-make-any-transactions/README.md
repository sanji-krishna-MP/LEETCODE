<!-- LEETHUB:HEADER_START -->
# 1581. Customer Who Visited but Did Not Make Any Transactions

- **Difficulty:** Easy
- **Topics:** Database
- **Problem Link:** [LeetCode](https://leetcode.com/problems/customer-who-visited-but-did-not-make-any-transactions)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

Table: Visits

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| visit_id    | int     |
| customer_id | int     |
+-------------+---------+
visit_id is the column with unique values for this table.
This table contains information about the customers who visited the mall.

 

Table: Transactions

+----------------+---------+
| Column Name    | Type    |
+----------------+---------+
| transaction_id | int     |
| visit_id       | int     |
| amount         | int     |
+----------------+---------+
transaction_id is column with unique values for this table.
This tabl...
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - Solution

- **Language:** MySQL
- **Submission Status:** Accepted
- **Time Complexity:** _Pending analysis_
- **Space Complexity:** _Pending analysis_
- **LeetCode Stats:** Runtime 1286 ms, Memory 0B

**Explanation:**

_No AI explanation added yet._

**Source Code:** [solutions/v1_solution.sql](solutions/v1_solution.sql)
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
