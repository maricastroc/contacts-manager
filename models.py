from dataclasses import dataclass

@dataclass
class Contact:
    name: str
    number: str
    email: str
    favorite: bool = False