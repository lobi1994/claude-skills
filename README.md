# Claude Skills

Selbstgebaute Skills für Claude (claude.ai und Claude Code).

| Skill | Befehl | Was er macht |
|---|---|---|
| [handoff](skills/handoff/SKILL.md) | `/handoff` | Erstellt eine `handoff.md` mit Ziel, Stand, Dateien, Änderungen, Fehlversuchen und nächsten Schritten, damit eine neue Session nahtlos weiterarbeiten kann. |
| [project-overview](skills/project-overview/SKILL.md) | `/project-overview` | Dokumentiert ein Projekt (Grundidee, Warum, Entscheidungen, Funktionen, Stand, Screenshots) als Markdown auf Deutsch und Englisch plus druckfreundliches PDF im Design von [lobi1994.github.io](https://lobi1994.github.io). |

## Installation

**claude.ai:** den Skill-Ordner als ZIP packen und unter *Einstellungen → Capabilities → Skills* hochladen.

**Claude Code:** den Skill-Ordner nach `~/.claude/skills/` kopieren:

```bash
cp -r skills/handoff skills/project-overview ~/.claude/skills/
```

`project-overview` braucht für Screenshots und PDF Node.js mit [Playwright](https://playwright.dev).
