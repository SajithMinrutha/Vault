import typer

from vault.database import *
from vault.utils import copy_to_clipboard

from .generator import generate


def get_entry(website):
    get_credential_by_website(website)


def create_entry(website, user_name, password):

    create_credential(website, user_name, password)


def list_entry():
    all_credentials = get_all_credentials()
    for credential in all_credentials:
        print(
            f"Website: {credential.website}, User Name: {credential.user_name}, Encrypted Password: {credential.encrypted_password}"
        )


def export_entry():
    pass


def edit_entry(website, user_name, password):
    edit_credential(website, user_name, password)


def remove_entry(website):
    removed = delete_credential(website)
    if removed:
        print("Credential Removed")
    print("couldn't remove credential")
    raise typer.Exit()


def generate_password():
    password = generate()
    copy_to_clipboard(password)
    print(f"Generated Password: {password}")

    return password
