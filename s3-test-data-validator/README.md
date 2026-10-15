# S3 Test Data Validator

## Project Overview

This project uses Python and AWS Lambda to retrieve JSON test data from an Amazon S3 bucket, validate its structure, and return an appropriate HTTP response.

It demonstrates cloud-based test data handling, input validation, error handling, and integration with AWS services.

## Technologies Used

- Python
- AWS Lambda
- Amazon S3
- Boto3 (AWS SDK for Python)
- JSON
- API Gateway (for HTTP requests, when configured)

## How It Works

1. Receives an HTTP request containing a `file` query parameter.
2. Checks whether the file name has been provided.
3. Retrieves the specified JSON file from an S3 bucket in the `eu-central-1` AWS region.
4. Reads the file content and parses the JSON data.
5. Validates that the following fields exist and contain non-empty values:
   - `title`
   - `description`
   - `environment`
   - `severity`
6. Returns a JSON response indicating success or failure.

## Example Test Data

The S3 bucket can contain a file named `test-data.json` with the following content:

```json
{
  "title": "Login fails with invalid password",
  "description": "Verify the error message for an invalid password",
  "environment": "QA",
  "severity": "High"
}
```

## Example Request

When the Lambda function is connected to API Gateway, the request can use the following format:

`GET /your-endpoint?file=test-data.json`

The actual API URL depends on your API Gateway configuration.

## Expected Responses

| Status code | Scenario |
|---|---|
| `200` | JSON file retrieved and required fields validated successfully |
| `400` | File query parameter is missing |
| `400` | One or more required fields are missing or empty |
| `500` | An error occurs while retrieving or processing the file |

Successful responses include a confirmation message and the validated test data. Error responses include a message describing the problem.

## QA Test Scenarios

- Verify successful retrieval of valid JSON test data.
- Verify that a missing `file` query parameter returns `400`.
- Verify that missing required fields return `400`.
- Verify that empty required field values are rejected.
- Verify handling of invalid JSON content.
- Verify handling of a file that does not exist in the S3 bucket.
- Verify behaviour when S3 access is denied.
- Validate the response status code and JSON response body.

## AWS Configuration

Before running the function:

1. Create an S3 bucket and upload the JSON test data.
2. Update `BUCKET_NAME` in the Python code with your bucket name.
3. Configure the Lambda execution role with the required `s3:GetObject` permission.
4. Ensure the Lambda function uses the `eu-central-1` region for the S3 client.
5. Configure API Gateway if the function needs to be called through an HTTP endpoint.

Boto3 is included in the standard AWS Lambda Python runtime environment. If running locally, install it with `pip install boto3` and configure AWS credentials securely.

## Learning Objectives

- Read JSON files from Amazon S3 using Python.
- Validate input data and required fields.
- Handle errors in an AWS Lambda function.
- Return HTTP status codes and JSON responses.
- Design API testing scenarios for positive and negative cases.

## Future Improvements

- Add automated unit tests using `pytest`.
- Add specific exception handling for invalid JSON and missing S3 objects.
- Add API tests using Postman.
- Integrate automated tests into a CI/CD pipeline.
- Extend validation to check field types and permitted values.

