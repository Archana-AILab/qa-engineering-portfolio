
import json


def lambda_handler(event, context):
    # Parse the request body
    try:
        body = json.loads(event.get("body") or "{}")
    except (json.JSONDecodeError, TypeError):
        return {
            "statusCode": 400,
            "body": json.dumps({
                "message": "Invalid JSON"
            })
        }

    # Check whether the description is provided
    description = body.get("description")

    if not isinstance(description, str) or not description.strip():
        return {
            "statusCode": 400,
            "body": json.dumps({
                "message": "Missing description"
            })
        }

    text = description.lower()

    # Default classification
    category = "General"
    confidence = 0.6

    # Identify authentication-related bugs
    if "login" in text or "password" in text:
        category = "Authentication"
        confidence = 0.85

    # Identify payment-related bugs
    if "payment" in text or "card" in text:
        category = "Payment"
        confidence = 0.9

    # Identify security-related bugs
    if "admin" in text and "access" in text:
        category = "Security"
        confidence = 0.95

    # Simulate a limitation for short descriptions
    if len(text) < 10:
        category = "Unknown"
        confidence = 0.4

    # Return the classification result
    return {
        "statusCode": 200,
        "body": json.dumps({
            "category": category,
            "confidence": confidence,
            "explanation": "Classification based on keyword matching"
        })
    }
