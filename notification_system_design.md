# Notification System Design

## Approach

The system fetches notifications from the provided protected API using a Bearer token.

Priority is calculated using:

1. Notification Type Weight

   * Placement = 3
   * Result = 2
   * Event = 1

2. Recency

   * More recent notifications receive higher priority.

Priority Score:

score = weight × large_constant + timestamp

This ensures type weight has higher importance while recency resolves ties.

## Efficient Top 10 Maintenance

A Min Heap of size 10 is maintained.

Algorithm:

* Insert notifications until heap size becomes 10.
* For each new notification:

  * Calculate score.
  * Compare with minimum score in heap.
  * Replace if higher priority.

Complexity:

* Heap Size = 10
* Time Complexity = O(n log 10)
* Effectively O(n)

This is efficient even when new notifications continuously arrive.

## Logging Middleware

A reusable logging middleware is created.

Purpose:

* Request logging
* Error logging
* Debugging

Logs are printed with timestamps.

## Output

The application prints the Top 10 unread priority notifications sorted by priority score.
