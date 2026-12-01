---
name: handoff
description: Erstellt eine kompakte handoff.md, mit der eine neue Claude-Session die Arbeit übernehmen kann. Wird mit /handoff ausgeführt. Auch verwenden, wenn der User "Handoff", "Übergabe", "Session übergeben" oder "handoff.md erstellen" sagt.
---

# /handoff

Erstelle eine `handoff.md`, mit der eine **neue Session ohne Vorwissen** sofort weiterarbeiten kann.

## Wichtigste Regel: herausfiltern statt kopieren

- Den Chat **nicht** nacherzählen oder kopieren.
- Nur die Informationen herausziehen, die für die 6 Abschnitte unten relevant sind.
- Alles andere weglassen: Smalltalk, Zwischenschritte, lange Erklärungen, Tool-Ausgaben.
- Pro Punkt höchstens 1–2 Zeilen, in Stichpunkten.

## Ablauf

1. Chatverlauf auswerten. Bei einem Git-Repo zusätzlich `git status` und `git diff --stat` ausführen, um geänderte Dateien zu prüfen.
2. `handoff.md` im aktuellen Arbeitsverzeichnis bzw. Projekt-Root schreiben (bestehende Datei überschreiben).
3. Dem User nur den Pfad und den nächsten Schritt in einer Zeile nennen.

## Aufbau (genau diese 6 Abschnitte, in dieser Reihenfolge)

```markdown
# Handoff: <Kurztitel>

## 1. Ziel
<1–2 Sätze: Was soll am Ende erreicht sein?>

## 2. Aktueller Stand
- <Wo stehen wir gerade? Was funktioniert bereits?>

## 3. Files in Arbeit
- `pfad/datei` – <woran gerade gearbeitet wird>

## 4. Änderungen
- `pfad/datei` – <was geändert wurde>

## 5. Versucht, hat nicht funktioniert
- <Ansatz> – <warum gescheitert>

## 6. Als Nächstes
1. <Konkreter nächster Schritt, sofort ausführbar>
2. …
```

## Regeln

- Sprache: wie der User (meist Deutsch).
- Pfade, Befehle und Namen exakt und in Backticks.
- Nichts erfinden. Wenn ein Abschnitt leer ist: „–“ eintragen.
- Keine Secrets (Keys, Tokens, Passwörter) aufnehmen.
