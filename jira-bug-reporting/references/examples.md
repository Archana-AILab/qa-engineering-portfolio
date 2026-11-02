# Bug Reporting Examples

## Example 1: Duplicate Chat Entries

### User Observation

Duplicate chat entries appear in the Mentor Hub table on slower systems.

### Structured Bug Report

**Summary**

Duplicate chat entries appear in the Mentor Hub table on slower systems.

**Description**

On slower systems, the same chat occasionally appears multiple times in the Mentor Hub table.

**Steps to Reproduce**

1. Log in to the application as a mentor.
2. Navigate to the Mentor Hub.
3. Observe the chat entries in the table, particularly when the system is responding slowly.
4. Check whether the same chat appears more than once.
5. Refresh the page and observe the entries again.

**Actual Result**

The same chat occasionally appears multiple times in the table. The duplicate entries remain visible until the page is refreshed.

**Expected Result**

Each chat should appear only once in the Mentor Hub table, regardless of system response time.

**Environment**

Not provided. Ask the tester to supply relevant environment details.

**Priority**

Not assessed. Requires impact assessment.

**Evidence**

Attach screenshots or screen recordings if supplied.

---

## Example 2: Last Interaction Timer Resets

### User Observation

Refreshing the Mentor Hub page twice resets the value in the Minutes since last interaction field to zero.

### Structured Bug Report

**Summary**

Minutes since last interaction resets to zero after refreshing the Mentor Hub.

**Description**

The Minutes since last interaction value appears to reset after refreshing the Mentor Hub page.

**Steps to Reproduce**

1. Log in to the application as a mentor.
2. Navigate to the Mentor Hub.
3. Allow a chat to remain inactive for five minutes.
4. Refresh the table.
5. Observe the Minutes since last interaction value.

**Actual Result**

The displayed value resets from five minutes to zero after refreshing.

**Expected Result**

The displayed inactivity duration should remain accurate after refreshing the page.

**Environment**

Not provided.

**Priority**

Not assessed.

**Evidence**

Attach available screenshots or recordings.

---

## Important

