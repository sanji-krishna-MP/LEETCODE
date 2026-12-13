<!-- LEETHUB:HEADER_START -->
# 1378. Replace Employee ID With The Unique Identifier

- **Difficulty:** Easy
- **Topics:** Database
- **Problem Link:** [LeetCode](https://leetcode.com/problems/replace-employee-id-with-the-unique-identifier/)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

Table: Employees

+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| id            | int     |
| name          | varchar |
+---------------+---------+
id is the primary key (column with unique values) for this table.
Each row of this table contains the id and the name of an employee in a company.

 

Table: EmployeeUNI

+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| id            | int     |
| unique_id     | int     |
+---------------+---------+
(id, unique_id) is the primary key (combination of columns with unique valu...
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - BruteForce_approach

- **Language:** MySQL
- **Submission Status:** Manual Save
- **Time Complexity:** O(N + M)
- **Space Complexity:** O(N + M)

**Explanation:**

The query performs a LEFT JOIN from Employees to EmployeeUNI on the id column, preserving every employee row even when no matching unique_id exists. For each employee, it returns the associated unique_id (or NULL if missing) alongside the employee's name. This directly implements the requirement to replace each employee's id with their unique identifier while keeping all employees in the output.

**Source Code:** [solutions/v1_bruteforce_approach.sql](solutions/v1_bruteforce_approach.sql)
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
