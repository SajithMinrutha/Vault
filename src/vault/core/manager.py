import json

import typer

from vault.database import *
from vault.utils import copy_to_clipboard

from .generator import generate


def get_entry(website):
    credentials = get_credential_by_website(website)
    if not credentials:
        print("No credentials found.")
        return
    for credential in credentials:
        password = get_decrypted_password(credential)
        print(
            f"Website: {credential.website}, User Name: {credential.user_name}, Password: {password}"
        )
        copy_to_clipboard(password)


def create_entry(website, user_name, password):
    create_credential(website, user_name, password)
    print("Credential added.")


def list_entry():
    all_credentials = get_all_credentials()
    if not all_credentials:
        print("No credentials found.")
        return
    for credential in all_credentials:
        password = get_decrypted_password(credential)
        print(
            f"Website: {credential.website}, User Name: {credential.user_name}, Password: {password}"
        )


def export_entry(file_path="vault_export.json"):
    all_credentials = get_all_credentials()
    if not all_credentials:
        print("No credentials to export.")
        return
    data = [
        {
            "website": c.website,
            "user_name": c.user_name,
            "password": get_decrypted_password(c),
        }
        for c in all_credentials
    ]
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print(f"Passwords exported to {file_path}.")


def edit_entry(website, user_name, password):
    credentials = get_credential_by_website(website)
    if not credentials:
        print("Couldn't find credential.")
        return
    updated = edit_credential(credentials[0].id, user_name, password)
    if updated:
        print("Credential updated.")
    else:
        print("Couldn't update credential.")


def remove_entry(website):
    credentials = get_credential_by_website(website)
    if not credentials:
        print("Couldn't find credential.")
        return
    removed = delete_credential(credentials[0].id)
    if removed:
        print("Credential removed.")
    else:
        print("Couldn't remove credential.")


def generate_password():
    password = generate()
    copy_to_clipboard(password)
    print(f"Generated Password: {password}")

    return password
