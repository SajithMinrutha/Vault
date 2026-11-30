import typer
from rich import print

from .manager import Manager


def handle_menu_input(user_input):
    if user_input == 1:
        website = typer.prompt("Enter the website", type=str)
        user_name = typer.prompt("Enter the username", type=str)
        password = typer.prompt("Enter the password", hide_input=True)
        Manager.set_password(website, user_name, password)
    elif user_input == 2:
    Manager.get_password()
    elif user_input == 3:
        Manager.remove_password()
    elif user_input == 4:
        Manager.edit_password()
    elif user_input == 5:
        Manager.generate_password()
    elif user_input == 6:
        Manager.list_passwords()
    elif user_input == 7:
        Manager.export_passwords()
    elif user_input == 8:
        print("Exiting your vault. Goodbye!")
        raise typer.Exit()
    else:
        print("Invalid input. Please try again.")
