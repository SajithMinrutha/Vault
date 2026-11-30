from vault.database import create_credential

from .generator import generate


class Manager:
    def __init__(self):
        pass

    @staticmethod
    def get_password():
        pass

    @staticmethod
    def set_password(website, user_name, password):

        create_credential(website, user_name, password)

    @staticmethod
    def list_passwords():
        pass

    @staticmethod
    def export_passwords():
        pass

    @staticmethod
    def edit_password():
        pass

    @staticmethod
    def remove_password():
        pass

    @staticmethod
    def generate_password():
        print(generate())

    @staticmethod
    def copy_password_to_clipboard():
        pass
