import typer
from rich import print

from .manager import Manager

manager = Manager()


def handle_menu_input(user_input):
    """
    Handle the user's menu input and call the appropriate function.

    Args:
        user_input (str): The user's input from the menu.
    """
    if user_input == "1":
        manager.set_password()
    elif user_input == "2":
        manager.get_password()
    elif user_input == "3":
        manager.remove_password()
    elif user_input == "4":
        manager.edit_password()
    elif user_input == "5":
        manager.generate_password()
    elif user_input == "6":
        manager.list_passwords()
    elif user_input == "7":
        manager.export_passwords()
    elif user_input == "8":
        print("Exiting the Password Manager. Goodbye!")
        raise typer.Exit()
    else:
        print("Invalid input. Please try again.")
