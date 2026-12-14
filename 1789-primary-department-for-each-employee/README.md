<!-- LEETHUB:HEADER_START -->
# 1789. Primary Department for Each Employee

- **Difficulty:** Easy
- **Topics:** Database
- **Problem Link:** [LeetCode](https://leetcode.com/problems/primary-department-for-each-employee)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

Table: Employee

+---------------+---------+
| Column Name   |  Type   |
+---------------+---------+
| employee_id   | int     |
| department_id | int     |
| primary_flag  | varchar |
+---------------+---------+
(employee_id, department_id) is the primary key (combination of columns with unique values) for this table.
employee_id is the id of the employee.
department_id is the id of the department to which the employee belongs.
primary_flag is an ENUM (category) of type ('Y', 'N'). If the flag is 'Y', the department is the primary department for the employee. If the flag is 'N', the departmen...
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - Grouping with Conditional Aggregation

- **Language:** MySQL
- **Submission Status:** Accepted
- **Time Complexity:** O(N) average (hash aggregation) or O(N log N) worst-case (sort-based aggregation), where N is the number of rows in the Employee table
- **Space Complexity:** O(M), where M is the number of distinct employees (groups)
- **LeetCode Stats:** Runtime 605 ms, Memory 0B

**Explanation:**

The solution groups all rows by employee_id. For each employee, it checks if they have only one department (COUNT = 1); if so, that department is returned. Otherwise, it selects the department where primary_flag is 'Y' by using a CASE expression inside MAX, which ignores NULLs and picks the primary department. This efficiently handles both single-department and multi-department employees in a single pass.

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
