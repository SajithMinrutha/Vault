import pyperclip


def copy_to_clipboard(text):
    pyperclip.copy(text)
    print("Password copied to clipboard.")
