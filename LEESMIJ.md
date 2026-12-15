# Secrets-skill

Door Steff Vanhaverbeke, [CoachSteff.live](https://coachsteff.live).

[English](README.md) · **Nederlands**

[![Release](https://img.shields.io/github/v/release/CoachSteff/secrets-skill?color=00BFFF&label=release)](https://github.com/CoachSteff/secrets-skill/releases)
[![Licence: MIT](https://img.shields.io/github/license/CoachSteff/secrets-skill?color=659E2E)](LICENSE)
[![Brand: all rights reserved](https://img.shields.io/badge/brand-all%20rights%20reserved-393939)](TRADEMARKS.md)
[![Purpose: educational example](https://img.shields.io/badge/purpose-educational%20example-393939)](CONTRIBUTING.md)
[![Contributions: not accepted](https://img.shields.io/badge/contributions-not%20accepted-393939)](CONTRIBUTING.md)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-393939)](https://www.python.org)
[![macOS | Windows | Linux](https://img.shields.io/badge/os-macOS%20%7C%20Windows%20%7C%20Linux-393939)](#installeren-één-keer)

> **Lesmateriaal, geen gemeenschapsproject.** Kopieer, fork en pas het vrij aan onder de MIT-licentie, zonder de
> naam CoachSteff. Issues en pull requests worden niet behandeld; zie [CONTRIBUTING.md](CONTRIBUTING.md).

Een skill voor je AI-agent (Claude Code, Codex, Gemini CLI, Cursor, …) die je API-sleutels en
wachtwoorden bewaart in de beveiligde kluis van je eigen computer, in plaats van in een bestand
of in een chat.

| Systeem | Kluis |
|---|---|
| macOS | Sleutelhangertoegang (Keychain) |
| Windows | Referentiebeheer (Credential Manager) |
| Linux | Secret Service (GNOME Keyring of KWallet) |

## Waarom

Een sleutel in een `.env`-bestand belandt vroeg of laat in git. Een sleutel die je in een chat
plakt, staat in een log bij iemand anders. In de kluis is hij versleuteld, en ontgrendeld zolang
jij aangemeld bent.

## Installeren (één keer)

Je hebt Python 3.9 of nieuwer nodig.

1. Kopieer de map `secrets` naar de skills-map van je agent, bijvoorbeeld `~/.claude/skills/`
   voor Claude Code.
2. Open een terminal in die map `secrets` en installeer de bibliotheek
   [keyring](https://pypi.org/project/keyring/):

   **macOS en Linux**
   ```bash
   python3 -m venv .venv
   .venv/bin/pip install keyring
   ```

   **Windows (PowerShell)**
   ```powershell
   py -m venv .venv
   .venv\Scripts\pip install keyring
   ```

3. Test: `python3 scripts/secret.py doctor` (Windows: `py scripts\secret.py doctor`). Je ziet
   welke kluis gebruikt wordt.

## Gebruiken

Een sleutel bewaren doe je **zelf**, in je terminal. Je typt of plakt de waarde in een verborgen
veld:

```bash
python3 scripts/secret.py set openai-key
```

Daarna vraag je aan je agent wat je wil, bijvoorbeeld "start mijn app met de OpenAI-sleutel".
Die gebruikt dan:

```bash
python3 scripts/secret.py run OPENAI_API_KEY=openai-key -- python app.py
```

Andere commando's: `check <naam>`, `delete <naam>`, `get <naam>`, `doctor`.

Er is bewust geen commando dat al je sleutels opsomt, en het script schrijft nergens een lijst
weg. Ook een naam als `bank-pass` verraadt al iets. Onthoud dus zelf welke namen je gebruikt. Op
een Mac vind je ze in Sleutelhangertoegang, onder `secrets-skill:`.

## Goed om te weten

- **Elke computer heeft zijn eigen kluis.** Werk je op twee toestellen, dan bewaar je de sleutel
  op allebei.
- **De Wachtwoorden-app op een Mac is iets anders.** Die toont je iCloud-sleutelhanger. Deze skill
  schrijft naar de lokale sleutelhanger, zodat je agent er ook zonder jou bij kan.
- **Linux zonder bureaublad (server, WSL):** daar draait vaak geen kluis, en dan zegt het script
  "no vault found". Op een desktop-Linux werkt het meteen. Op WSL kan je beter de sleutel als
  omgevingsvariabele in je sessie zetten dan hem in een bestand te bewaren.
- **Heb je een sleutel ooit in een chat of bestand gezet?** Maak dan bij de aanbieder een nieuwe
  aan en verwijder de oude. Verplaatsen alleen is niet genoeg.

## Licentie

Code en documentatie: [MIT](LICENSE). De naam CoachSteff: alle rechten voorbehouden, zie
[TRADEMARKS.md](TRADEMARKS.md).
