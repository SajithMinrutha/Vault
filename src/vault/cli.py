import typer
from rich import print
from rich.console import Console, Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from .core import handle_menu_input
from .core.manager import *
from .database import check_user, create_user, init_db

app = typer.Typer(help="Vault - Password Manager CLI Application")
console = Console()


@app.callback()
def main(ctx: typer.Context):
    init_db()
    if ctx.invoked_subcommand in ("init", "help", None):
        return
    if not check_user():
        console.print("[bold red]Vault is not initialized![/bold red]")
        console.print("Please run [bold cyan]vault init[/bold cyan] first.")
        raise typer.Exit()
    if ctx.invoked_subcommand not in (
        "add",
        "gen",
    ):
        password = typer.prompt("Enter your Vault password", hide_input=True)
        if not check_password(password):
            console.print("[bold red]Incorrect Vault password.[/bold red]")
            raise typer.Exit()


@app.command()
def init():
    if check_user():
        print("[bold red]Vault is already initialized.[/bold red]")
        raise typer.Exit()

    user_name = typer.prompt("Enter your Username")
    password = typer.prompt("Enter your Vault password", hide_input=True)
    repeat_password = typer.prompt("Repeat your Vault password", hide_input=True)

    if password != repeat_password:
        print("[bold red]Passwords do not match.[/bold red]")
        raise typer.Exit()

    create_user(user_name, password)

    print("[bold green]Vault initialized successfully![/bold green]")


@app.command()
def menu():
    menu_text = Text()
    menu_text.append("Welcome to the Password Manager CLI!\n\n", style="bold cyan")
    menu_text.append("Please choose an option:\n\n")
    menu_text.append("1. Add a new password\n")
    menu_text.append("2. Get a password\n")
    menu_text.append("3. Remove a password\n")
    menu_text.append("4. Edit an existing password\n")
    menu_text.append("5. Generate a new random password\n")
    menu_text.append("6. List all stored passwords\n")
    menu_text.append("7. Export passwords\n")
    menu_text.append("8. Exit\n")

    panel = Panel(
        menu_text,
        title="Available Commands",
        title_align="left",
        border_style="magenta",
        padding=(1, 2),
    )

    while True:
        console.clear()
        console.print(panel)
        user_input = typer.prompt("", type=int)
        handle_menu_input(user_input)
        input("\nPress any key to return to the menu...")


@app.command()
def add(website: str, user_name: str, password: str):
    """Add a new password to the vault"""
    create_entry(website, user_name, password)


@app.command()
def get(website: str):
    """Get a password from the vault"""
    get_entry(website)


@app.command()
def remove(website: str):
    """Remove a password from the vault"""
    remove_entry(website)


@app.command()
def edit(website: str, user_name: str, password: str):
    """Edit an existing password in the vault"""
    edit_entry(website, user_name, password)


@app.command()
def help():
    """Display help information for the CLI application"""

    subcommand_dict = {
        "init": "Initialize the password vault",
        "get": "Get a password",
        "add": "Add a new password",
        "list": "List all stored passwords",
        "edit": "Edit an existing password",
        "remove": "Remove a password",
        "gen": "Generate a new password",
        "export": "Export passwords",
    }
    flags_dict = {
        "--help": "to get help for a command",
    }
    table_commands = Table(
        title=None,
        show_header=False,
        header_style="bold magenta",
        padding=(0, 2),
        box=None,
        expand=True,
    )
    table_flags = Table(
        title=None,
        show_header=False,
        header_style="bold magenta",
        padding=(0, 2),
        box=None,
        expand=True,
    )
    table_flags.add_column("Flag", style="bold red", width=15)
    table_flags.add_column("Description")
    table_commands.add_column("Command", style="bold red", width=18)
    table_commands.add_column("Description")

    for sub_command, description in subcommand_dict.items():
        table_commands.add_row(f"[bold red]{sub_command}[/bold red]", description)
    for flag, description in flags_dict.items():
        table_flags.add_row(f"[bold red]{flag}[/bold red]", description)
    panel = Panel(
        Group(
            Text("Commands", style="bold cyan"),
            table_commands,
            Text("Flags", style="bold cyan"),
            table_flags,
        ),
        title="Available Commands",
        title_align="left",
        border_style="magenta",
        padding=(1, 2),
    )

    console.print(panel)

    print("""Usage: 
        vault [command] [flags]""")


@app.command()
def gen():
    """Generate a new random password"""
    generate_password()


@app.command()
def list():
    """List all stored passwords"""
    list_entry()


@app.command()
def export():
    """Export all stored passwords"""
    export_entry()


if __name__ == "__main__":
    app()
