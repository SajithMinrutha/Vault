from .generator import generate


class Manager:
    def __init__(self):
        pass

    def get_password(self):
        pass

    def set_password(self):

        pass

    def list_passwords(self):
        pass

    def export_passwords(self):
        pass

    def edit_password(self):
        pass

    def remove_password(self):
        pass

    @staticmethod
    def generate_password():
        print(generate())

    def copy_password_to_clipboard(self):
        pass
