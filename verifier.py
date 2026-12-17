"""Check the user's CAPTCHA answer."""


def verify_answer(user_answer, correct_answer):
    """Return True when the entered answer matches, including its letter case."""
    # Remove spaces from the beginning and end of the user's input.
    cleaned_user_answer = user_answer.strip()

    # Compare the cleaned input with the answer exactly. Python's string
    # comparison is case-sensitive, so 'a' and 'A' count as different letters.
    if cleaned_user_answer == correct_answer:
        return True

    # Return False when the text does not match.
    return False
