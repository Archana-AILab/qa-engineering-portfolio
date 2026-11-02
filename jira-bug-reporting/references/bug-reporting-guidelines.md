# Bug Reporting Guidelines

## 1. General Principles

Every bug report should be:
- Clear and easy to understand.
- Concise but sufficiently detailed.
- Objective and based on observed behaviour.
- Reproducible wherever possible.
- Free from assumptions and invented information.

## 2. Writing the Summary

The summary should:
- Identify the affected functionality.
- Describe the unexpected behaviour.
- Be specific and concise.
- Avoid vague titles such as "Application not working".

Recommended format:

[Unexpected behaviour] + [Affected functionality]

Example:

Duplicate chat entries appear in the Mentor Hub table on slower systems.

## 3. Steps to Reproduce

- Use numbered steps.
- Start with the initial application state.
- Include the actions performed by the tester.
- Keep each step clear and sequential.
- Do not add actions that the tester did not perform.

## 4. Actual Result

Describe exactly what happened.

Include:
- What the application displayed or did.
- When the behaviour occurred.
- Whether the behaviour was consistent or intermittent.

## 5. Expected Result

Describe the intended behaviour.

Use documented requirements or confirmed acceptance criteria where available.

If the expected behaviour is unclear, ask the user rather than making assumptions.

## 6. Environment

Capture relevant information, including:
- Browser and version.
- Operating system.
- Device type.
- Application environment (Development, Test, Staging or Production).

Only include information that is known.

## 7. Evidence

Use available evidence to support the report.

Examples:
- Screenshots.
- Screen recordings.
- Browser console errors.
- Network logs.
- Relevant error messages.

Do not claim evidence is attached unless it has actually been supplied and attached.

## 8. Intermittent Issues

For intermittent defects, record:
- How frequently the issue occurs, if known.
- Whether it depends on timing or system performance.
- Whether refreshing or repeating the action changes the behaviour.

Do not describe an intermittent issue as consistently reproducible.

## 9. Duplicate Detection

Before creating a new bug:
- Check for existing bugs with similar summaries.
- Compare the affected functionality.
- Compare actual and expected behaviour.
- Do not automatically assume similar bugs are duplicates.

If a possible duplicate is found, show it to the user for confirmation.

## 10. Final Review

Before creating a Jira bug, check:
- Is the summary meaningful?
- Are the reproduction steps understandable?
- Are actual and expected results distinct?
- Is the environment recorded where available?
- Is the priority reasonable?
- Has any information been invented?
- Has supplied evidence been included where supported?