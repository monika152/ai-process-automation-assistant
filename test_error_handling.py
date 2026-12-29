from assistant import handle_gemini_error
from google.genai import errors

test_cases = [
    (429, "RESOURCE_EXHAUSTED"),
    (503, "UNAVAILABLE"),
    (500, "INTERNAL"),
    (403, "PERMISSION_DENIED")
]

for code, status in test_cases:

    error = errors.APIError(
        code=code,
        response_json={
            "error": {
                "code": code,
                "status": status,
                "message": "Simulated API error"
            }
        }
    )

    message = handle_gemini_error(error)

    print(f"\nHTTP {code}:")
    print(message)