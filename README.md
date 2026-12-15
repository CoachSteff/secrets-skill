# Secrets skill

By Steff Vanhaverbeke, [CoachSteff.live](https://coachsteff.live).

**English** · [Nederlands](README.nl.md)

[![Release](https://img.shields.io/github/v/release/CoachSteff/secrets-skill?color=00BFFF&label=release)](https://github.com/CoachSteff/secrets-skill/releases)
[![Licence: MIT](https://img.shields.io/github/license/CoachSteff/secrets-skill?color=659E2E)](LICENSE)
[![Brand: all rights reserved](https://img.shields.io/badge/brand-all%20rights%20reserved-393939)](TRADEMARKS.md)
[![Purpose: educational example](https://img.shields.io/badge/purpose-educational%20example-393939)](CONTRIBUTING.md)
[![Contributions: not accepted](https://img.shields.io/badge/contributions-not%20accepted-393939)](CONTRIBUTING.md)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-393939)](https://www.python.org)
[![macOS | Windows | Linux](https://img.shields.io/badge/os-macOS%20%7C%20Windows%20%7C%20Linux-393939)](#install-once)

> **Teaching material, not a community project.** Copy, fork and adapt it freely under the MIT licence, without the
> CoachSteff name. Issues and pull requests are not handled; see [CONTRIBUTING.md](CONTRIBUTING.md).

A skill for your AI agent (Claude Code, Codex, Gemini CLI, Cursor, …) that keeps your API keys
and passwords in your own computer's secure vault, instead of in a file or a chat.

| System | Vault |
|---|---|
| macOS | Keychain |
| Windows | Credential Manager |
| Linux | Secret Service (GNOME Keyring or KWallet) |

## Why

A key in a `.env` file ends up in git sooner or later. A key you paste into a chat sits in
someone else's log. In the vault it is encrypted, and unlocked only while you are signed in.

## Install (once)

You need Python 3.9 or newer.

1. Copy the `secrets` folder into your agent's skills folder, for example `~/.claude/skills/`
   for Claude Code.
2. Open a terminal in that `secrets` folder and install the
   [keyring](https://pypi.org/project/keyring/) library:

   **macOS and Linux**
   ```bash
   python3 -m venv .venv
   .venv/bin/pip install keyring
   ```

   **Windows (PowerShell)**
   ```powershell
   py -m venv .venv
   .venv\Scripts\pip install keyring
   ```

3. Test it: `python3 scripts/secret.py doctor` (Windows: `py scripts\secret.py doctor`). It shows
   which vault is in use.

## Use

You store a key **yourself**, in your terminal. You type or paste the value into a hidden field:

```bash
python3 scripts/secret.py set openai-key
```

Then you ask your agent for what you want, for example "start my app with the OpenAI key". It
runs:

```bash
python3 scripts/secret.py run OPENAI_API_KEY=openai-key -- python app.py
```

Other commands: `check <name>`, `delete <name>`, `get <name>`, `doctor`.

There is deliberately no command that lists all your keys, and the script never writes a list
anywhere. Even a name like `bank-pass` gives something away. So remember which names you use. On
a Mac you find them in Keychain Access, under `secrets-skill:`.

## Good to know

- **Every computer has its own vault.** If you work on two devices, store the key on both.
- **The Passwords app on a Mac is something else.** It shows your iCloud Keychain. This skill
  writes to the local login keychain, so your agent can reach it without you.
- **Linux without a desktop (servers, WSL):** there is often no vault running, and the script
  says "no vault found". On a desktop Linux it works straight away. On WSL, setting the key as an
  environment variable for your session is better than keeping it in a file.
- **Ever put a key in a chat or a file?** Create a new one at the provider and delete the old
  one. Moving it is not enough.

## Licence

Code and documentation: [MIT](LICENSE). The CoachSteff name: all rights reserved, see
[TRADEMARKS.md](TRADEMARKS.md).
