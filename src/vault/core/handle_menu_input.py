import typer
from rich import print

from .manager import *


def handle_menu_input(user_input):
    if user_input == 1:
        website = typer.prompt("Enter the website", type=str)
        user_name = typer.prompt("Enter the username", type=str)
        password = typer.prompt("Enter the password", hide_input=True)
        create_credential(website, user_name, password)
    elif user_input == 2:
        website = typer.prompt("Enter the website", type=str)
        get_entry(website)
    elif user_input == 3:
        website = typer.prompt("Enter the website", type=str)
        delete_credential(website)
    elif user_input == 4:
        website = typer.prompt("Enter the website", type=str)
        user_name = typer.prompt("Enter the username", type=str)
        password = typer.prompt("Enter the password", hide_input=True)
        edit_entry(website, user_name, password)
    elif user_input == 5:
        generate_password()
    elif user_input == 6:
        list_entry()
    elif user_input == 7:
        export_entry()
    elif user_input == 8:
        print("Exiting your vault. Goodbye!")
        raise typer.Exit()
    else:
        print("Invalid input. Please try again.")
