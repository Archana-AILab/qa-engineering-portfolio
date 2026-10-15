
import json
import boto3

s3 = boto3.client("s3", region_name="eu-central-1")

BUCKET_NAME = "qa-ticket-analyzer-archana-raopn"


def lambda_handler(event, context):
    # Get the file name from the URL query parameter
    query_parameters = event.get("queryStringParameters") or {}
    file_name = query_parameters.get("file")

    if not file_name:
        return {
            "statusCode": 400,
            "body": json.dumps({
                "message": "Missing file query parameter"
            })
        }

    try:
        # Read the file from S3
        response = s3.get_object(
            Bucket=BUCKET_NAME,
            Key=file_name
        )

        # Convert the file content into a Python string
        file_content = response["Body"].read().decode("utf-8")

        # Convert JSON text into a Python dictionary
        test_data = json.loads(file_content)

        # Check that all required fields exist and are not empty
        required_fields = [
            "title",
            "description",
            "environment",
            "severity"
        ]

        if not all(test_data.get(field) for field in required_fields):
            return {
                "statusCode": 400,
                "body": json.dumps({
                    "message": "Invalid test data structure",
                    "requiredFields": required_fields,
                    "receivedData": test_data
                })
            }

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Test data loaded successfully",
                "testData": test_data
            })
        }

    except Exception as error:
        return {
            "statusCode": 500,
            "body": json.dumps({
                "message": "Could not read test data from S3",
                "error": str(error)
            })
        }

