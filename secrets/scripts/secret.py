#!/usr/bin/env python3
"""Store and read secrets in the operating system's own vault.

  secret.py set <name>                 store a value (hidden prompt, or piped in)
  secret.py get <name>                 print the value (for scripts, never for chat)
  secret.py check <name>               say whether it exists and how long it is
  secret.py delete <name>              remove it
  secret.py run VAR=name ... -- cmd    run cmd with secrets as environment variables
  secret.py doctor                     show which vault is in use on this computer

The vault is macOS Keychain, Windows Credential Manager or Linux Secret Service,
reached through the Python 'keyring' library. Nothing is ever written to a file:
not the values, and not the names either.
"""
import getpass
import os
import subprocess
import sys
from pathlib import Path

SERVICE_PREFIX = "secrets-skill:"
ACCOUNT = "agent"
SKILL_DIR = Path(__file__).resolve().parent.parent


def venv_python():
    if os.name == "nt":
        return SKILL_DIR / ".venv" / "Scripts" / "python.exe"
    return SKILL_DIR / ".venv" / "bin" / "python"


try:
    import keyring
    import keyring.errors
except ImportError:
    # Not installed for this Python: use the skill's own .venv if setup made one.
    vp = venv_python()
    in_venv = Path(sys.prefix).resolve() == (SKILL_DIR / ".venv").resolve()
    if vp.exists() and not in_venv:
        sys.exit(subprocess.call([str(vp), __file__, *sys.argv[1:]]))
    sys.exit(
        "secret: the 'keyring' library is missing. Run the setup once:\n"
        "  macOS/Linux:  python3 -m venv .venv && .venv/bin/pip install keyring\n"
        "  Windows:      py -m venv .venv && .venv\\Scripts\\pip install keyring\n"
        f"(from the folder {SKILL_DIR})"
    )


def fail(msg, code=1):
    print(f"secret: {msg}", file=sys.stderr)
    sys.exit(code)


def service(name):
    return SERVICE_PREFIX + name


def vault_call(fn, *args):
    try:
        return fn(*args)
    except keyring.errors.NoKeyringError:
        fail(
            "no vault found on this computer. On Linux, install and unlock a Secret Service\n"
            "  (GNOME Keyring or KWallet). Headless servers and WSL often have none; see the README."
        )
    except keyring.errors.KeyringError as e:
        fail(f"the vault refused: {e}")


def cmd_set(name):
    if sys.stdin.isatty():
        val = getpass.getpass(f"Value for {name} (input hidden, press Enter when done): ")
    else:
        val = sys.stdin.read()
        if val.endswith("\n"):
            val = val[:-1].rstrip("\r")
    trimmed = val.strip()
    if trimmed != val:
        print("secret: trimmed surrounding whitespace", file=sys.stderr)
    if not trimmed:
        fail("refusing to store an empty value", 2)
    vault_call(keyring.set_password, service(name), ACCOUNT, trimmed)
    back = vault_call(keyring.get_password, service(name), ACCOUNT)
    if back != trimmed:
        fail("stored, but reading it back did not match")
    print(f"stored: {name} ({len(trimmed)} characters, read back OK)", file=sys.stderr)


def cmd_get(name):
    val = vault_call(keyring.get_password, service(name), ACCOUNT)
    if val is None:
        fail(f"no secret called '{name}'. Store it with: secret.py set {name}")
    sys.stdout.write(val)
    if sys.stdout.isatty():
        sys.stdout.write("\n")


def cmd_check(name):
    val = vault_call(keyring.get_password, service(name), ACCOUNT)
    if val is None:
        fail(f"{name}: NOT in this computer's vault")
    print(f"{name}: present, {len(val)} characters", file=sys.stderr)


def cmd_delete(name):
    if vault_call(keyring.get_password, service(name), ACCOUNT) is None:
        fail(f"no secret called '{name}', nothing deleted")
    vault_call(keyring.delete_password, service(name), ACCOUNT)
    print(f"deleted: {name}", file=sys.stderr)


def cmd_run(args):
    if "--" not in args:
        fail("usage: secret.py run VAR=name [VAR=name ...] -- command [args]", 2)
    split = args.index("--")
    pairs, command = args[:split], args[split + 1:]
    if not command:
        fail("nothing to run after --", 2)
    env = dict(os.environ)
    for pair in pairs:
        var, sep, name = pair.partition("=")
        if not sep or not var or not name:
            fail(f"'{pair}' is not VAR=name", 2)
        val = vault_call(keyring.get_password, service(name), ACCOUNT)
        if val is None:
            fail(f"no secret called '{name}' (needed for {var})")
        env[var] = val
    sys.exit(subprocess.call(command, env=env, shell=(os.name == "nt")))


def cmd_doctor():
    print(f"python:  {sys.executable}")
    print(f"vault:   {keyring.get_keyring()}")


def main(argv):
    if not argv or argv[0] in ("-h", "--help", "help"):
        print(__doc__.strip())
        return
    op, rest = argv[0], argv[1:]
    if op == "doctor":
        return cmd_doctor()
    if op == "run":
        return cmd_run(rest)
    if op in ("set", "get", "check", "delete"):
        if len(rest) != 1:
            fail(f"usage: secret.py {op} <name>", 2)
        return {"set": cmd_set, "get": cmd_get, "check": cmd_check, "delete": cmd_delete}[op](rest[0])
    fail(f"unknown command '{op}'. Try: secret.py --help", 2)


if __name__ == "__main__":
    main(sys.argv[1:])
