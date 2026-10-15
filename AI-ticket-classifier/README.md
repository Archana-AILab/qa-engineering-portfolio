# Bug Report Classifier

## Project Overview

This project uses Python and AWS Lambda to classify bug reports based on keywords in their descriptions. It accepts a JSON request, identifies a potential bug category, and returns a category, confidence score, and explanation.

The project also explores the limitations of rule-based classification by testing ambiguous descriptions, overlapping keywords, and misleading information.

## Technologies Used

- Python
- AWS Lambda
- JSON
- API Gateway (for HTTP integration)
- Postman (for API testing)

## How It Works

1. Receives a bug report description through a JSON request body.
2. Validates the request and checks whether a description has been provided.
3. Converts the description to lowercase for case-insensitive keyword matching.
4. Checks for predefined keywords to determine the bug category.
5. Assigns a predefined confidence score.
6. Returns the classification result as a JSON response.

## Bug Categories

| Category | Matching keywords | Confidence |
|---|---|---|
| Authentication | `login`, `password` | 0.85 |
| Payment | `payment`, `card` | 0.90 |
| Security | Both `admin` and `access` | 0.95 |
| General | No matching keywords | 0.60 |
| Unknown | Description shorter than 10 characters | 0.40 |

The classification rules execute in sequence, so later matching rules can override earlier results. The short-description rule can also override a previous classification.

## Example Request

```json
{
  "description": "User cannot login to the application"
}
```

## Example Response

```json
{
  "category": "Authentication",
  "confidence": 0.85,
  "explanation": "Classification based on keyword matching"
}
```

## Input Validation

The Lambda function handles the following situations:

- Missing description
- Empty or whitespace-only description
- Description with an invalid data type
- Malformed JSON request body

Invalid input returns HTTP `400`, while a valid request returns HTTP `200`.

## QA Test Scenarios

The project can be tested using the following scenarios:

- Verify correct classification for authentication, payment, and security descriptions.
- Verify that unmatched descriptions return the General category.
- Test uppercase and lowercase keywords.
- Test empty, missing, and invalid descriptions.
- Test descriptions shorter than 10 characters and those exactly 10 characters long.
- Test descriptions containing keywords from multiple categories.
- Test keywords appearing within larger words, such as `cardholder`.
- Test ambiguous and contradictory bug reports.
- Verify HTTP status codes and JSON response fields.
- Check whether the returned category reflects the intended issue or is misleading due to keyword matching.

## Test Data

The `confusing_bug_reports.json` file contains ambiguous bug descriptions designed to challenge the classification rules.

These examples help identify potential false classifications, keyword conflicts, and limitations in the current approach.

## Known Limitations

- This is a rule-based classifier, not a trained AI model.
- Classification depends on predefined keywords rather than understanding the meaning or context of a report.
- Overlapping keywords can cause later rules to override earlier classifications.
- Keywords appearing in irrelevant context can produce misleading results.
- Confidence values are hard-coded and are not statistically calibrated probabilities.

## Future Improvements

- Add automated unit tests using Python and pytest.
- Implement data-driven API tests using Postman.
- Improve classification rules and boundary-case handling.
- Compare rule-based classification with an AI-based approach.
- Integrate automated tests into a CI/CD pipeline.
- Add test reports to document classification accuracy and known limitations.

## Learning Objectives

This project demonstrates practical learning in Python, AWS Lambda, JSON handling, API validation, negative testing, boundary-value analysis, data-driven testing, and identifying classification defects.
