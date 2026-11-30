import typer

from vault.database import *

from .generator import generate


def get_credentials(website):
    get_credential_by_website(website)


def set_password(website, user_name, password):

    create_credential(website, user_name, password)


def list_credentials():
    all_credentials = get_all_credentials()
    for credential in all_credentials:
        print(
            f"Website: {credential.website}, User Name: {credential.user_name}, Encrypted Password: {credential.encrypted_password}"
        )


def export_credentials():
    pass


def edit_credentials(website):
    pass


def remove_credential(website):
    removed = remove_credential(website)
    if removed:
        print("Credential Removed")
    print("couldn't remove credential")
    raise typer.Exit()


def generate_password():
    print(generate())


def copy_password_to_clipboard():
    pass
