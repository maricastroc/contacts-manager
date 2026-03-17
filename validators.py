import re

def validate_name(name: str) -> None:
    if not name.strip():
        raise ValueError("Invalid name.")
    
def validate_email(email: str) -> None:
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    if not re.match(pattern, email):
        raise ValueError("Invalid email.")
    
def validate_number(number: str) -> None:
    if not re.match(r"^\+?[\d\s\-\(\)]+$", number):
        raise ValueError("Invalid phone number.")