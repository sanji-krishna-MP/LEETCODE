<!-- LEETHUB:HEADER_START -->
# 1148. Article Views I

- **Difficulty:** Easy
- **Topics:** Database
- **Problem Link:** [LeetCode](https://leetcode.com/problems/article-views-i)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

Table: Views

+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| article_id    | int     |
| author_id     | int     |
| viewer_id     | int     |
| view_date     | date    |
+---------------+---------+
There is no primary key (column with unique values) for this table, the table may have duplicate rows.
Each row of this table indicates that some viewer viewed an article (written by some author) on some date. 
Note that equal author_id and viewer_id indicate the same person.

 

Write a solution to find all the authors that viewed at least one of their own ar...
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - Filter and Deduplicate

- **Language:** MySQL
- **Submission Status:** Accepted
- **Time Complexity:** O(N log N) (or O(N) with hash-based distinct)
- **Space Complexity:** O(K) where K is the number of matching authors
- **LeetCode Stats:** Runtime 482 ms, Memory 0B

**Explanation:**

The solution selects rows where the author viewed their own article by comparing `author_id` and `viewer_id`. It then removes duplicate author IDs with `DISTINCT` so each author appears only once. Finally, the results are ordered by `author_id` as required. This single‑pass filter plus deduplication yields the list of authors who have viewed their own articles.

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
