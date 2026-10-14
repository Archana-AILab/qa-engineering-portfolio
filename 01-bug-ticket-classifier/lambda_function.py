import json
import random


def lambda_handler(event, context):

    # Parse the request body
    try:
        body = json.loads(event.get("body", "{}"))

    except json.JSONDecodeError:
        return {
            "statusCode": 400,
            "body": json.dumps({
                "message": "Invalid JSON format"
            })
        }

    # Get required fields
    title = body.get("title")
    description = body.get("description")
    environment = body.get("environment")
    severity = body.get("severity")

    # Validate required fields
    if not title or not description or not environment or not severity:
        return {
            "statusCode": 400,
            "body": json.dumps({
                "message": "Missing required fields",
                "requiredFields": [
                    "title",
                    "description",
                    "environment",
                    "severity"
                ]
            })
        }

    # Default values
    category = "General Bug"
    risk_level = "Low"

    # Combine title and description
    text = f"{title} {description}".lower()

    # Categorise the bug
    if "login" in text:
        category = "Authentication Bug"

    if "payment" in text:
        category = "Payment Bug"
        risk_level = "High"

    if "security" in text or "password" in text:
        category = "Security Bug"
        risk_level = "High"

    # High or critical severity = high risk
    if severity.lower() in ["high", "critical"]:
        risk_level = "High"

    # Return result
    return {
        "statusCode": 200,
        "body": json.dumps({
            "ticketId": "QA-" + str(random.randint(0, 9999)),
            "category": category,
            "riskLevel": risk_level,
            "suggestedTests": [
                "Verify the issue using the provided environment",
                "Check API response status and response body",
                "Validate behavior for positive and negative scenarios"
            ],
            "aiSummary": (
                f"This ticket was classified as "
                f"{category} with {risk_level} risk."
            )
        })
    }
