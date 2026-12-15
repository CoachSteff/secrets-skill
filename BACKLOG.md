---
title: Backlog — secrets-skill
project: secrets-skill
next_id: 7
last_groomed: 2026-12-15
---

## Doing

## Ready
### B-003 Test the skill on Windows  `P1`
- Added: 2026-12-15 · source: Steff
- Done when: on Windows 10/11, `doctor` reports `WinVaultKeyring`, and set, check, get, run (exit code passed through) and delete behave as on macOS; the key is visible in Credential Manager as `secrets-skill:<name>`.

### B-004 Test the skill on Linux  `P1`
- Added: 2026-12-15 · source: Steff
- Done when: on a desktop Linux, `doctor` reports a SecretService backend and the same commands behave as on macOS; on a headless Linux or WSL, the script stops with "no vault found" instead of a traceback.

## Open

## Blocked

## Done
### B-006 Rename LEESMIJ.md to README.nl.md  `P2`
- Done: 2026-12-15 · evidence: README.nl.md present, README.md links it, no LEESMIJ references left · source: Steff
- Released: v0.1.2

### B-005 Make the README English, with a Dutch LEESMIJ.md  `P1`
- Done: 2026-12-15 · evidence: README.md in English, LEESMIJ.md in Dutch, each links the other at the top · source: Steff
- Released: v0.1.1

### B-001 Build a cross-platform secrets skill  `P1`
- Done: 2026-12-15 · evidence: macOS run of set, check, get, run (exit 7 passed through), delete, empty value refused, unknown name and bad usage exit non-zero; no file written outside the vault
- Released: v0.1.0

### B-002 Publish as an educational example  `P1`
- Done: 2026-12-15 · evidence: LICENSE (MIT), TRADEMARKS.md, CONTRIBUTING.md, README notice and badges, issues off
- Released: v0.1.0

## Dropped
