from manager import ContactManager
from helpers import get_valid_input
from validators import validate_name, validate_email, validate_number

def main():
  manager = ContactManager()

  while True:
    print("\nContact List Manager Menu")
    print("\n1. Add Contact")
    print("2. See Contacts")
    print("3. Edit Contact")
    print("4. Toggle Favorite")
    print("5. Delete Contact")
    print("6. Search Contact")
    print("7. Exit")

    option = input("\nEnter your choice: ")

    if not option.isdigit():
      print('\nInvalid choice.')
      continue
    
    option = int(option)

    if option < 1 or option > 7:
      print('\nInvalid Choice.')
      continue

    elif option == 1:
      try:
        name = get_valid_input("\nName: ", validate_name)
        email = get_valid_input("\nEmail: ", validate_email)
        number = get_valid_input("\nNumber: ", validate_number)


        manager.add_contact(name, number, email)
        print("\nContact successfully added!")

      except ValueError as e:
        print(e)

    elif option == 2:
      try:
        print(manager.list_contacts())

      except ValueError as e:
        print(e)

    elif option == 3:
      try:
        print(manager.list_contacts())

        while True:
          index_input = input("\nEnter contact index: ")

          if not index_input.isdigit():
              print("\nInvalid contact index.")
              continue

          index = int(index_input) - 1

          if index < 0 or index >= len(manager.contacts):
              print("\nInvalid contact index.")
              continue

          break

        new_name = get_valid_input("\nNew name (empty to keep): ", validate_name)
        new_number = get_valid_input("\nNew number (empty to keep): ", validate_number)
        new_mail = get_valid_input("\nNew e-mail (empty to keep): ", validate_email)

        while True:
          favorite_input = input("\nIs contact favorite? (y/n or empty): ").strip().lower()

          if favorite_input in ("y", "n", ""):
            break

          print('\nInvalid option.')

        new_favorite_input = None

        if favorite_input == "y":
            new_favorite_input = True
        elif favorite_input == "n":
            new_favorite_input = False

        manager.edit_contact(index, new_name, new_number, new_mail, new_favorite_input)

        print('\nContact successfully updated!')
      except ValueError as e:
        print(e)

    elif option == 4:
      try:
        print(manager.list_contacts())

        while True:
          index_input = input("\nEnter the contact index: ")

          if not index_input.isdigit():
              print("\nInvalid contact index.")
              continue

          index = int(index_input) - 1

          if index < 0 or index >= len(manager.contacts):
              print("\nInvalid contact index.")
              continue

          break

        manager.favorite_contact(index)

        print('\nContact successfully updated!')
      except ValueError as e:
        print(e)

    elif option == 5:
      try:
        print(manager.list_contacts())

        while True:
          index_input = input("\nEnter the contact index you want to delete: ")

          if not index_input.isdigit():
              print("\nInvalid contact index.")
              continue

          index = int(index_input) - 1

          if index < 0 or index >= len(manager.contacts):
              print("\nInvalid contact index.")
              continue

          break

        manager.delete_contact(index)

        print('\nContact successfully deleted!')
      except ValueError as e:
        print(e)
    elif option == 6:
      user_input = input("Please, insert contact's name: ").strip()

      if not user_input:
        print("Invalid search.")
        continue

      print(manager.search_contact(user_input))
    elif option == 7:
      break

  print('See you soon!')

if __name__ == "__main__":
    main()