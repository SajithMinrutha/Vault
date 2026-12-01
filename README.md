# Vault

Vault is a CLI password manager for securely storing and managing login credentials.

## Features

- Master password lock using Argon2 hashing
- AES-256-GCM encryption with the key stored in your system keyring
- Interactive menu and direct CLI commands
- Random password generator with clipboard copy
- Export credentials to JSON

## Install

Using `uv` (works on macOS and Windows):

```bash
uv tool install git+https://github.com/SajithMinrutha/Vault.git
```

Using `pip` (requires Python 3.14+):

```bash
pip install git+https://github.com/SajithMinrutha/Vault.git
```

Or from a local clone:

```bash
git clone https://github.com/SajithMinrutha/Vault.git
cd Vault
uv tool install .
```

## Update

If installed with `uv`:

```bash
uv tool upgrade password-manager
```

If installed with `pip`:

```bash
pip install --upgrade git+https://github.com/SajithMinrutha/Vault.git
```

## Uninstall

If installed with `uv`:

```bash
uv tool uninstall password-manager
```

If installed with `pip`:

```bash
pip uninstall password-manager
```

## Usage

Initialize the vault first:

```bash
vault init
```

Open the interactive menu:

```bash
vault menu
```

Or use the commands directly:

```bash
vault add <website> <username> <password>
vault get <website>
vault list
vault edit <website> <username> <password>
vault remove <website>
vault gen
vault export
vault help
```

## Tests

```bash
uv sync
uv run pytest -v
```
