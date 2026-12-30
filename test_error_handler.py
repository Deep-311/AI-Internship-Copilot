from error_handler import handle_error
from safe_assessment import safe_assess_internship
import json


# Test 1: Timeout

assert handle_error(TimeoutError()) == (
    "The request timed out. Please try again."
)

print("Error handling test 1 passed!")


# Test 2: Connection error

assert handle_error(ConnectionError()) == (
    "Connection failed. Please check your internet connection."
)

print("Error handling test 2 passed!")


# Test 3: Invalid JSON

error = json.JSONDecodeError("Invalid JSON", "", 0)

assert handle_error(error) == (
    "The AI returned an invalid response. Please try again."
)

print("Error handling test 3 passed!")


# Test 4: Validation error

assert handle_error(ValueError()) == (
    "The information could not be processed. Please check your inputs."
)

print("Error handling test 4 passed!")


# Test 5: Unexpected error

assert handle_error(RuntimeError()) == (
    "An unexpected error occurred. Please try again."
)

print("Error handling test 5 passed!")


# Test 6: Empty student profile

output = safe_assess_internship("", "Data Analyst Intern")

assert output["success"] is False
assert output["data"] is None
assert output["error"] == (
    "Please provide your student profile or resume."
)

print("Error handling test 6 passed!")


# Test 7: Empty job description

output = safe_assess_internship("Rahul knows Python", "")

assert output["success"] is False
assert output["data"] is None
assert output["error"] == (
    "Please provide the internship job description."
)

print("Error handling test 7 passed!")


# Test 8: Whitespace input

output = safe_assess_internship("   ", "Data Analyst Intern")

assert output["success"] is False

print("Error handling test 8 passed!")


print("\nAll 8 error handling tests passed!")