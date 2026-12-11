<!-- LEETHUB:HEADER_START -->
# 1141. User Activity for the Past 30 Days I

- **Difficulty:** Easy
- **Topics:** Database
- **Problem Link:** [LeetCode](https://leetcode.com/problems/user-activity-for-the-past-30-days-i/)
<!-- LEETHUB:HEADER_END -->

<!-- LEETHUB:UNDERSTANDING_START -->
## Problem Understanding

Table: Activity

+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| user_id       | int     |
| session_id    | int     |
| activity_date | date    |
| activity_type | enum    |
+---------------+---------+
This table may have duplicate rows.
The activity_type column is an ENUM (category) of type ('open_session', 'end_session', 'scroll_down', 'send_message').
The table shows the user activities for a social media website. 
Note that each session belongs to exactly one user.

 

Write a solution to find the daily active user count for a period of 30 days ending...
<!-- LEETHUB:UNDERSTANDING_END -->

<!-- LEETHUB:HISTORY_START -->
## Solution History

### V1 - Brute Force Approach

- **Language:** MySQL
- **Submission Status:** Manual Save
- **Time Complexity:** O(N) where N is the number of rows in the Activity table (full scan). With an index on activity_date, it could be O(log N + M) where M is rows in the date range.
- **Space Complexity:** O(N) worst-case for temporary storage during grouping and distinct counting.

**Explanation:**

The query selects the activity_date (aliased as day) and counts distinct user_ids for each day. It filters rows to only those between June 28, 2019 and July 27, 2019 (inclusive). The GROUP BY clause aggregates rows by day, and COUNT(DISTINCT user_id) ensures each user is counted only once per day. The result shows daily active users for the past 30 days.

**Source Code:** [solutions/v1_brute_force_approach.sql](solutions/v1_brute_force_approach.sql)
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
