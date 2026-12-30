from google.genai import errors
import json


def handle_error(error):

    if isinstance(error, errors.APIError):

        status_code = error.code

        if status_code in [401, 403]:
            return "AI service authentication failed. Check the API configuration."

        elif status_code == 429:
            return "AI usage limit reached. Please try again later."

        elif status_code in [500, 502, 503, 504]:
            return "The AI service is temporarily unavailable. Please try again."

        else:
            return "The AI service could not process your request."

    elif isinstance(error, TimeoutError):
        return "The request timed out. Please try again."

    elif isinstance(error, ConnectionError):
        return "Connection failed. Please check your internet connection."

    elif isinstance(error, json.JSONDecodeError):
        return "The AI returned an invalid response. Please try again."

    elif isinstance(error, ValueError):
        return "The information could not be processed. Please check your inputs."

    else:
        return "An unexpected error occurred. Please try again."