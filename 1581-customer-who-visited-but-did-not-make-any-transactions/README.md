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

### V1 - Left Join with Null Filter and Group By

- **Language:** MySQL
- **Submission Status:** Accepted
- **Time Complexity:** O(V + T)
- **Space Complexity:** O(V)
- **LeetCode Stats:** Runtime 1286 ms, Memory 0B

**Explanation:**

The solution first joins each visit with its corresponding transaction (if any) using a LEFT JOIN. Visits without a matching transaction will have NULL in the transaction columns. The WHERE clause keeps only those visits where transaction_id IS NULL, meaning the customer visited but made no transaction. Finally, it groups the remaining visits by customer_id and counts them to get the number of such visits per customer.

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
