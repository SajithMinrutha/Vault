# Vault

A CLI password manager for securely storing and managing login credentials.

## Features

- Master password authentication hashed with **Argon2**
- Credential encryption using **AES-256-GCM**, with the encryption key stored in your OS keyring
- Interactive menu mode (`vault menu`) and direct CLI commands
- Random 16-character password generator with automatic clipboard copy
- Export stored credentials to JSON

## Installation

### Using `uv` (Recommended — macOS & Windows)

`uv` automatically handles Python 3.14 and installs `vault` globally in your terminal:

```bash
uv tool install git+https://github.com/SajithMinrutha/Vault.git
```

### Using `pip` (Python 3.14+)

```bash
pip install git+https://github.com/SajithMinrutha/Vault.git
```

### From a local clone

```bash
git clone https://github.com/SajithMinrutha/Vault.git
cd Vault
uv tool install .
```

After installing, verify it works from any terminal:

```bash
vault --help
```

## Usage

Initialize your vault first:

```bash
vault init
```

Launch the interactive menu:

```bash
vault menu
```

Or run commands directly:

```bash
vault add <website> <username> <password>   # Add a new credential
vault get <website>                         # Get password and copy to clipboard
vault list                                  # List all stored credentials
vault edit <website> <username> <password>  # Update an existing credential
vault remove <website>                      # Remove a credential
vault gen                                   # Generate a random password
vault export                                # Export credentials to vault_export.json
vault help                                  # Show command summary
```

## Development & Testing

```bash
uv sync
uv run pytest -v
```
