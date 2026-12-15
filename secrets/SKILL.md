---
name: secrets
description: Store, check and use API keys and passwords in the computer's own vault (macOS Keychain, Windows Credential Manager, Linux Secret Service) instead of in files or chat. Use when the user wants to save an API key, when a script or MCP server needs a key, or when you are about to put a key in a .env or config file.
---

# Secrets — keys live in the vault, never in files or chat

One script, `scripts/secret.py`, works the same on macOS, Windows and Linux. It stores each
secret under the name you give it, in the operating system's own encrypted vault. Nothing is
written to a file: not the value, and not a list of names either, because even a name says
which services someone uses.

Call it with `python3` on macOS and Linux and with `py` (or `python`) on Windows:

```
python3 <this-skill>/scripts/secret.py <command>
```

## The rules you follow

1. **Never ask the user to paste a key into the chat.** A key that was in a chat must be
   replaced at the provider, because it may be logged. If they paste one anyway, say so and tell
   them to rotate it.
2. **Never print, quote or log a value.** Use `check` to see whether a key exists. Use `get` only
   inside a command whose output you do not show, and prefer `run`.
3. **Never write a value into a file**, not in `.env`, not in a config, not in code. Reference
   the *name* instead.
4. **The user types the value, not you.** To store a key, give the user the `set` command to run
   in their own terminal. It asks for the value with hidden input.

## Commands

| Goal | Command |
|---|---|
| User stores a key (they run this themselves) | `secret.py set openai-key` |
| Does the key exist? | `secret.py check openai-key` |
| Run a program that needs keys | `secret.py run OPENAI_API_KEY=openai-key -- python app.py` |
| Remove a key | `secret.py delete openai-key` |
| Which vault is in use? | `secret.py doctor` |

`run` puts the secrets into the program's environment variables for that one run only, and
nothing lands on disk. It is also the way to start an MCP server that needs a key: make the
server's command `python3` with the arguments
`<this-skill>/scripts/secret.py run API_KEY=my-key -- npx some-mcp-server`.

## Naming

Lowercase with dashes, the service first: `openai-key`, `github-token`. A key with several parts
gets one name per part: `shop-user`, `shop-pass`. There is no `list` command, so you ask the user
which name they used, or `check` the name you expect.

## When it fails

- **"the 'keyring' library is missing"**: the one-time setup was not done. Show the user the
  setup lines from the error message; they run them from this skill's folder.
- **"no vault found"** (mostly Linux servers and WSL): there is no Secret Service running. See the
  README. Do not fall back to a plain-text file without telling the user what that costs them.
- **"NOT in this computer's vault"**: vaults are per computer. A key stored on a laptop is not on
  a desktop; the user runs `set` there too.
