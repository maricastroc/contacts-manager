def get_valid_input(prompt, validator):
  while True:
    value = input(prompt).strip()

    try:
        validator(value)
        return value
    except ValueError as e:
        print(f"\n{e}")