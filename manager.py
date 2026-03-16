from models import Contact
from validators import validate_email, validate_number

class ContactManager:
  def __init__(self):
    self.contacts: list[Contact] = []

  def add_contact(self, name: str, number: str, email: str) -> None:
    if not name.strip():
      raise ValueError('Invalid name.')
    
    if not number.strip():
      raise ValueError('Invalid number.')
    
    validate_number(number.strip())
    
    if not email.strip():
      raise ValueError('Invalid email.')
    
    validate_email(email.strip())

    self.contacts.append(Contact(name, number, email))

  def list_contacts(self) -> str:
    if not self.contacts:
      raise ValueError('\nNo contacts yet.')
    
    result = ['\nList of all contacts:']

    for index, contact in enumerate(self.contacts):
      favorite = "[ ⭐ ]" if contact.favorite else "[  ]"
      
      result.append(
        f"{index + 1}. {favorite} {contact.name}\n"
        f"   {contact.number}\n"
        f"   {contact.email}")

    return "\n".join(result)
    
  def edit_contact(
    self, index: int,
    new_name: str | None = None,
    new_number: str | None = None,
    new_email: str | None = None,
    favorite: bool | None = None
  ) -> None:
    if index < 0 or index >= len(self.contacts):
      raise ValueError('Invalid contact index.')
    
    contact = self.contacts[index]

    if new_name is not None:
      if not new_name.strip():
        raise ValueError('Invalid contact name.')
      contact.name = new_name

    if new_number is not None:
      if not new_number.strip():
        raise ValueError('Invalid contact number.')
      
      validate_number(new_number.strip())
      contact.number = new_number

    if new_email is not None:
      if not new_email.strip():
        raise ValueError('Invalid contact email.')
      
      validate_email(new_email.strip())
      contact.email = new_email

    if favorite is not None:
      contact.favorite = favorite

  def favorite_contact(self, index: int) -> None:
    if index < 0 or index >= len(self.contacts):
      raise ValueError('Invalid contact index.')
    
    self.contacts[index].favorite = not self.contacts[index].favorite

  def delete_contact(self, index: int) -> None:
    if index < 0 or index >= len(self.contacts):
      raise ValueError('Invalid contact index.')
    
    self.contacts.pop(index)

  def list_favorite_contacts(self) -> str:
    if not self.contacts:
      return "\nNo contacts yet."

    favorite_contacts = [contact for contact in self.contacts if contact.favorite]

    if not favorite_contacts:
      return "\nNo favorite contacts yet."
    
    result = ["\nHere are all your favorite contacts:"]

    for index, contact in enumerate(favorite_contacts):
      favorite = "[ ⭐ ]" if contact.favorite else ""
      
      result.append(
        f"{index + 1}. {favorite} {contact.name}\n"
        f"   {contact.number}\n"
        f"   {contact.email}"
    )

    return "\n".join(result)
  
  def search_contact(self, name: str) -> str:
    matches = [contact for contact in self.contacts if name.lower() in contact.name.lower()]

    if not matches:
      return "\nNo contacts found."
    
    result = ['\nSearch results:']

    for index, contact in enumerate(matches):
      favorite = "[ ⭐ ]" if contact.favorite else ""
      
      result.append(
        f"{index + 1}. {favorite} {contact.name}\n"
        f"   {contact.number}\n"
        f"   {contact.email}"
    )
      
    return "\n".join(result)