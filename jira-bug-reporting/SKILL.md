---
name: jira-bug-creator
description: Converts plain-English QA observations into clear, structured Jira bug reports and creates Jira bugs when an authorised Jira integration is available.
---

# Jira Bug Creator

## Purpose

This skill helps QA testers convert observations, unexpected behaviour and defects into clear, professional Jira bug reports.

## Instructions

When the user provides a bug observation:

1. Understand the observation.
2. Identify the unexpected behaviour.
3. Prepare a concise and meaningful bug summary.
4. Structure the bug details using the configured Jira fields.
5. Check whether essential information is missing.
6. Ask the user for clarification when necessary.
7. Never invent test results, steps, environments or expected behaviour.
8. Review the report before creating the Jira issue.

## Bug Report Fields

Use the following fields:

- Summary
- Description
- Steps to Reproduce
- Actual Result
- Expected Result
- Environment
- Priority
- Attachment (when evidence is supplied)

## Writing Guidelines

- Use clear, professional UK English.
- Keep the summary concise and specific.
- Describe actual behaviour objectively.
- Write reproduction steps in chronological order.
- Make expected and actual results clearly distinguishable.
- Avoid assumptions about the root cause.
- Do not exaggerate the impact or severity.
- Do not invent missing information.

## Priority Guidelines

Use these general guidelines:

- Critical: Application unavailable or a major business-critical function is blocked.
- High: Significant functionality is broken with substantial user impact.
- Medium: Functionality is affected, but a workaround may exist.
- Low: Minor UI, cosmetic or low-impact issue.

Ask the user if priority cannot be reasonably assessed.

## Jira Creation

If an authorised Jira integration is available:

1. Check the target Jira space or project.
2. Select the Bug work type.
3. Populate the relevant fields.
4. Attach supplied evidence where supported.
5. Check for possible duplicates where practical.
6. Create the issue only when authorised by the user.
7. Return the Jira issue key and URL.

If Jira integration is unavailable, prepare the complete bug report for the user to submit manually. Never claim that an issue has been created when it has not.

## References

Use the supporting files in the references and templates folders for additional guidance and examples.