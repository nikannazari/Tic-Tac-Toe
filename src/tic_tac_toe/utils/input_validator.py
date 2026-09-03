def get_valid_cell() -> int:
    while True:
        user_input = input(
            "Enter a cell number (1-9): "
        )

        try:
            cell = int(user_input)
        except ValueError:
            print("Please enter a number.")
            continue

        if 1 <= cell <= 9:
            return cell

        print("Please enter a number between 1 and 9.")