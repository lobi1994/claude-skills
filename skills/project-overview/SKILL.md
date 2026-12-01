---
name: project-overview
description: Erstellt oder aktualisiert eine Projektübersicht (Grundidee, Warum, Entscheidungen, Hauptfunktionen, Stand, Screenshots) als Markdown auf Deutsch und Englisch, plus ein präsentierbares, druckfreundliches PDF (heller Modus) im Design von lobi1994.github.io. Wird mit /project-overview ausgeführt. Auch verwenden, wenn der User "Projektübersicht", "Project Overview", "Projekt für die Website zusammenfassen" oder "Projekt-PDF" sagt.
---

# /project-overview

Ziel: eine **vollständige Projektdokumentation**, erstellt, wenn ein Projekt an einem guten Punkt ist. Sie ist **präsentierbar** (PDF) und **schnell von KI lesbar** (Markdown mit Frontmatter).

Vollständig heißt: **alle** Hauptfunktionen, nicht nur die öffentlich bekannten. Quellen sind Code, Projektordner, der aktuelle Chat und der User.

## Ausgabe

Im Projekt-Root:
```
project-overview/
├── overview.de.md   ← Quelle (Deutsch)
├── overview.en.md   ← Quelle (Englisch, gleicher Inhalt)
├── overview.pdf     ← erzeugt, Standard: Deutsch
├── overview.html    ← Zwischenschritt fürs PDF
└── images/          ← Screenshots
```
Die Markdown-Dateien sind die Quelle. Das PDF wird immer **aus** ihnen erzeugt und nie von Hand bearbeitet.

## Ablauf

### 1. Neu oder Update?
Gibt es `project-overview/overview.de.md` schon, wird sie gelesen und **aktualisiert**: Nur Neues ergänzen, Veraltetes korrigieren und `updated` setzen. Rückfragen gibt es dann nur zu dem, was sich geändert hat.

### 2. Selbst recherchieren (vor jeder Frage)
- Den **ganzen Projektordner** durchgehen, nicht nur das README. Funktionen stecken oft nur im Code: Routen, Seiten, Komponenten, geplante Jobs, Skripte, Konfiguration.
- Den **aktuellen Chat** auswerten: besprochene Funktionen, Entscheidungen und Gründe.
- `README`, `package.json` bzw. die Manifest-Dateien und die Ordnerstruktur lesen, daraus Stack und Funktionen ableiten.
- Die letzten 30 Commits mit `git log --oneline -30` lesen, daraus Verlauf und Stand ableiten.
- Eine `handoff.md` lesen, falls vorhanden: Sie enthält Ziel, Stand und nächste Schritte.
- Gibt es eine Projektseite auf der Website, liegt sie im Repo `lobi1994/lobi1994.github.io` als `<projekt>.html`. Wenn das Repo erreichbar ist, als Quelle nutzen.

### 3. Freigabe: Was darf rein?
Vor dem Schreiben dem User eine **kompakte Liste aller gefundenen Funktionen und Infos** zeigen, gruppiert nach Quelle:
```
Gefunden – darf das alles ins Dokument?
📁 Code/Projektordner: 1. … 2. …
💬 Chat: 3. …
🌐 Website/README: 4. …
→ Antworte mit "alles", oder nenne die Nummern, die raus sollen bzw. nur intern sind.
```
- Auf **„alles“** wird alles übernommen.
- Was der User als **nur intern** nennt, wird im Markdown so eingeschlossen: `<!-- intern -->` … `<!-- /intern -->`. Intern heißt: steht im PDF, aber **nicht** auf der Website.
- Was **raus** soll, wird nirgends erwähnt.
- Typisch intern: Funktionen, die nicht auf der öffentlichen Website stehen. Im Zweifel als intern vorschlagen, statt zu raten.

### 4. Kurzes Interview: nur was nicht herauszufinden war
Diese Fragen in **derselben Nachricht** wie die Freigabe stellen. Das **Warum** steht nicht im Code. Höchstens 5 Fragen, nummeriert und kurz. Typische Fragen:
1. Was war der Auslöser bzw. die Grundidee?
2. Welches Problem löst es, und für wen?
3. Warum `<Technologie/Entscheidung X>` statt einer Alternative?
4. Warum gibt es `<Funktion Y>`?
5. Was ist der aktuelle Status, und was kommt als Nächstes?

**Immer zusätzlich fragen:** „Gibt es Funktionen oder Details, die ich nicht gefunden habe, z. B. weil sie nicht auf der Website stehen? Die dürfen ins PDF.“

Wo du schon eine plausible Antwort hast, formulierst du sie als Vorschlag zum Bestätigen („Stimmt das: …?“). Nichts erfinden: Unklares wird markiert als `<!-- TODO: … -->`.

### 5. Screenshots: automatisch, dann bestätigen lassen
1. URL bestimmen: Live-Link aus README oder Website. Gibt es keinen, die App lokal starten (Skill `run` nutzen, falls vorhanden).
2. Screenshots machen: Startseite und **möglichst ein Bild pro Hauptfunktion**, desktop und bei Web-Apps auch mobile:
   ```bash
   node <skill-dir>/scripts/capture.cjs shot <url> project-overview/images/<name>.png desktop
   node <skill-dir>/scripts/capture.cjs shot <url> project-overview/images/<name>-mobile.png mobile
   ```
   Screenshots laufen standardmäßig im hellen Modus, weil das beim Drucken Toner spart. Will der User den dunklen Look: `SCHEME=dark` voranstellen.
   Für Unterseiten oder Zustände (Dialog offen usw.) das Skript bei Bedarf um Klicks erweitern.
3. Bilder **dem User zeigen** und fragen: „Passen diese Bilder, oder willst du welche ersetzen bzw. eigene hochladen?“
4. Eigene Bilder des Users haben Vorrang. Sie landen ebenfalls in `images/`.
5. Klappt kein automatischer Screenshot: sagen, warum, und den User um Bilder bitten.

### 6. Markdown schreiben (DE und EN)
Beide Dateien folgen exakt dieser Struktur. Die englische Datei ist eine natürliche Übersetzung, kein Wort für Wort.

```markdown
---
title: <Projektname>
type: <z. B. Web app · Android · Making>
status: <Idee | In Arbeit | Live | Pausiert>   # EN: Idea | In progress | Live | Paused
summary: <1 Satz: was es ist>
stack: [<Tech>, <Tech>]
link: <Live-URL oder Repo>
repo: <GitHub-URL>
updated: <YYYY-MM-DD>
cover: images/<hauptbild>.png
lang: de
---

## Grundidee            <!-- EN: The idea -->
<2–3 Sätze: Was ist es?>

## Warum                 <!-- EN: Why -->
<Problem, Zielgruppe, Auslöser>

## Warum genau so        <!-- EN: Why this way -->
| Entscheidung | Grund | Alternative verworfen |
|---|---|---|

## So funktioniert's     <!-- EN: How it works (optional, bei mehreren Bausteinen) -->
1. **<Baustein>** – <1 Satz>
2. …

## Hauptfunktionen       <!-- EN: Key features -->
### <Funktion>
**Was:** … **Warum:** …
![<Beschreibung>](images/<bild>.png)

<!-- intern -->
### <Funktion, die nicht auf die Website soll>
**Was:** … **Warum:** …
<!-- /intern -->

## Stand & nächste Schritte   <!-- EN: Status & next steps -->
- **Stand:** …
- **Als Nächstes:** 1. … 2. …

## Galerie               <!-- EN: Gallery -->
![…](images/….png)
```

Regeln: **alle** freigegebenen Hauptfunktionen aufnehmen. Kurz und konkret, in Stichpunkten statt Fließtext. Jede Funktion bekommt ein *Warum*. Interne Inhalte stehen in beiden Sprachen gleich markiert. Keine Secrets, keine privaten Daten in Screenshots (vorher prüfen).

### 7. PDF erzeugen
1. `assets/template.html` aus dem Skill-Ordner kopieren nach `project-overview/overview.html`.
2. Die Platzhalter `{{…}}` aus dem Frontmatter füllen:
   - `{{cover_image}}` → `cover`; gibt es kein Cover, die Zeile löschen.
   - `{{stack}}` mit ` · ` verbinden.
   - Labels auf Deutsch: `label_updated` = „Stand“, `label_author` = „Autor“; auf Englisch: „Updated“, „Author“.
3. `{{content}}`: den Markdown-Body selbst in sauberes HTML umwandeln:
   - Jede `##`-Sektion in ein eigenes `<section>`.
   - Die `<!-- intern -->`-Blöcke **mit** ins PDF übernehmen. Das PDF ist die vollständige Version.
   - Jede Funktion: `<div class="feature"><div><h3>…</h3><p>…</p></div><figure><img src="images/…"><figcaption>…</figcaption></figure></div>`. Das ergibt Text links und Bild rechts. Funktionen ohne Bild werden automatisch einspaltig.
   - Ist ein Bild sehr breit (Breite/Höhe > 1,6): `class="feature wide"`, dann steht es in voller Breite unter dem Text.
   - „So funktioniert's“ als `<div class="steps"><div><small>01</small><b>…</b><span>…</span></div>…</div>`.
   - Die Galerie in `<div class="gallery">` (3 Spalten). Nur Bilder, die nicht schon bei einer Funktion stehen.
4. PDF rendern:
   ```bash
   node <skill-dir>/scripts/capture.cjs pdf project-overview/overview.html project-overview/overview.pdf
   ```
   Fehlt Playwright: `npm i playwright` und `npx playwright install chromium`, oder Chrome direkt nutzen: `chrome --headless --print-to-pdf=overview.pdf overview.html`.
5. **Alle Seiten** als Bild prüfen, z. B. mit `pdftoppm -r 50 -png`. Nichts darf abgeschnitten sein, und es darf keine leeren oder halb leeren Seiten geben. Bei großen Lücken: Bilder verkleinern oder Funktionen umsortieren.
6. Ein englisches PDF (`overview.en.pdf`) nur auf Wunsch erzeugen.

### 8. Rückmeldung (kurz, ADHS-Stil)
```
✅ Project Overview: <Projekt>
📄 overview.pdf · 📝 overview.de.md / overview.en.md · 🖼 <n> Bilder
<⚠️ offene TODOs, falls vorhanden>

▶ Nächster Schritt: <z. B. "PDF anschauen" oder "Bilder bestätigen">
```
