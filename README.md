# Password-Manager
# Password-Manager

A simple, local password manager written in Python. Credentials are encrypted with [Fernet](https://cryptography.io/en/latest/fernet/) (from the `cryptography` library) before being stored in a local database, so nothing is saved in plain text.

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![Encryption](https://img.shields.io/badge/encryption-Fernet-informational)
![Storage](https://img.shields.io/badge/storage-local%20SQLite-003B57)
![License](https://img.shields.io/badge/license-MIT-green)

<!-- Add a screenshot or GIF of the app here:
![Password-Manager demo](docs/demo.gif)
-->

> **Educational project.** This manager is built for learning how encryption and local storage work. For real, high-value accounts, use an audited password manager.

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Security Notes](#security-notes)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)

## Features

- Encrypts stored passwords with Fernet (AES-128-CBC with HMAC-SHA256 authentication)
- Generates an encryption key automatically on first run
- Stores the vault locally, with no cloud or network dependency
- Separate modules for encryption, database access, and the interface

<!-- Add or remove items to match what the app can do, for example:
- Add, view, edit, and delete saved entries
- Copy a password to the clipboard
- Search entries by site or username
- Built-in password generator
-->

## Project Structure

```text
Password-Manager/
├── main.py            # Application entry point
├── ui.py              # User interface
├── crypto.py          # Key handling and encrypt/decrypt (Fernet)
├── database.py        # Database operations for the vault
├── requirements.txt   # Python dependencies
├── secret.key         # Generated on first run (do NOT commit)
└── vault.db           # Generated vault database (do NOT commit)
```

## How It Works

```mermaid
flowchart LR
    A[User input] --> B[ui.py]
    B --> C[crypto.py<br/>Fernet encrypt]
    C --> D[database.py]
    D --> E[(vault.db)]
    E --> D
    D --> F[crypto.py<br/>Fernet decrypt]
    F --> B
```

1. On first run, `crypto.py` generates a Fernet key and saves it to `secret.key`.
2. When you save a credential, the password is encrypted before it reaches the database.
3. `database.py` stores the encrypted value in `vault.db`.
4. When you view a credential, the stored value is read back and decrypted with the same key.

## Requirements

- Python 3.8+
- [`cryptography`](https://pypi.org/project/cryptography/)
- Any other packages listed in `requirements.txt`

## Installation

```bash
git clone https://github.com/rudradevil619-byte/Password-Manager.git
cd Password-Manager
python -m venv .venv
```

Activate the virtual environment:

```bash
# Linux/macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

On the first launch, `secret.key` and `vault.db` are created in the project folder. **Back up `secret.key` somewhere safe.** If it is lost, your saved passwords cannot be decrypted.

## Security Notes

- **Never commit `secret.key` or `vault.db`.** Anyone with both files can read your passwords. Add them to `.gitignore`:

  ```gitignore
  secret.key
  vault.db
  .venv/
  __pycache__/
  ```

- The key file is stored in plain text next to the vault, so anyone with access to your computer's files can decrypt the vault. A master password is on the roadmap.
- Fernet protects data at rest, but it does not protect against malware or someone using your logged-in session.
- Keep backups of both `secret.key` and `vault.db` in a secure location.

## Roadmap

- [ ] Master password with a key derived from it (PBKDF2, scrypt, or Argon2)
- [ ] Auto-lock after inactivity
- [ ] Clear the clipboard after copying a password
- [ ] Password strength meter and generator
- [ ] Encrypted export and import
- [ ] Unit tests for `crypto.py` and `database.py`
- [ ] Keep the key out of the project folder (OS keyring or user config directory)

## Contributing

Issues and pull requests are welcome. For larger changes, please open an issue first to discuss what you would like to change.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
