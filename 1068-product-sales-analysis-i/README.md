<!-- LEETHUB:HEADER_START -->
# 1068. Product Sales Analysis I

- **Difficulty:** Easy
- **Topics:** Database
- **Problem Link:** [LeetCode](https://leetcode.com/problems/product-sales-analysis-i)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

Table: Sales

+-------------+-------+
| Column Name | Type  |
+-------------+-------+
| sale_id     | int   |
| product_id  | int   |
| year        | int   |
| quantity    | int   |
| price       | int   |
+-------------+-------+
(sale_id, year) is the primary key (combination of columns with unique values) of this table.
product_id is a foreign key (reference column) to Product table.
Each row of this table shows a sale on the product product_id in a certain year.
Note that the price is per unit.

 

Table: Product

+--------------+---------+
| Column Name  | Type    |
+--------------+-------...
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - Solution

- **Language:** MySQL
- **Submission Status:** Accepted
- **Time Complexity:** _Pending analysis_
- **Space Complexity:** _Pending analysis_
- **LeetCode Stats:** Runtime 1080 ms, Memory 0B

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
