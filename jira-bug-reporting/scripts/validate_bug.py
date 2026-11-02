
def validate_bug(bug):
    """
    Checks whether a Jira bug report contains
    the essential information.
    """

    required_fields = [
        "summary",
        "steps_to_reproduce",
        "actual_result",
        "expected_result"
    ]

    missing_fields = []

    for field in required_fields:
        value = bug.get(field)

        if not value or not str(value).strip():
            missing_fields.append(field)

    if missing_fields:
        print("Bug report is incomplete.")
        print("Missing fields:")

        for field in missing_fields:
            print(f"- {field}")

        return False

    print("Bug report validation successful.")
    return True


# Example bug report    
sample_bug = {
    "summary": "Duplicate chat entries appear in Mentor Hub",
    "steps_to_reproduce": "1. Log in\n2. Open Mentor Hub\n3. Observe chat entries",
    "actual_result": "Duplicate entries appear.",
    "expected_result": "Each chat should appear only once."
}

if __name__ == "__main__":
    validate_bug(sample_bug)
