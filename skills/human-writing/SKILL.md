---
name: human-writing
description: Schreibt oder überarbeitet Texte auf Deutsch oder Englisch so, dass sie keine typischen KI-Muster enthalten (Grundlage sind die Wikipedia-Seiten „Signs of AI writing“ und „Anzeichen für KI-generierte Inhalte“, kombiniert). Wird mit /human-writing ausgeführt. Unbedingt auch verwenden, wenn der User einen Text „menschlich“, „natürlich“, „nicht nach KI klingend“ oder „ohne KI-Floskeln“ haben will, sagt „klingt zu sehr nach ChatGPT“, „de-KI-fizieren“, „humanize“, „KI-Muster entfernen“, oder einen Text prüfen lassen will, ob er nach KI klingt. Gilt für jede Textart, also E-Mail, Bewerbung, Artikel, Wiki-Text, Bericht, Social-Media-Post, Website-Text.
---

# /human-writing

Schreibe Texte, die keine der bekannten KI-Muster enthalten, oder überarbeite einen vorhandenen Text so, dass sie verschwinden.

Die komplette Musterliste (Englisch + Deutsch, mit Beispielwörtern und Gegenmittel) steht in `references/patterns.md`. Lies sie beim ersten Einsatz in einer Session ganz. Die Kurzfassung unten reicht nicht, um alle Muster zu kennen, sie zeigt nur, worauf es am meisten ankommt.

## Warum das wichtig ist

KI-Texte fallen nicht durch einzelne Wörter auf, sondern weil sie statistisch zum Durchschnitt tendieren: konkrete, ungewöhnliche Fakten werden durch allgemeine, positiv klingende Floskeln ersetzt („Erfinder der ersten Waggonkupplung“ wird zu „visionärer Industriepionier“). Das Gegenmittel ist deshalb immer dasselbe: **konkret statt allgemein, direkt statt umschrieben, nur sagen, was man weiß.** Wer das verinnerlicht, vermeidet die meisten Muster automatisch.

## Ablauf

1. **Auftrag klären** (nur fragen, wenn es wirklich fehlt): Sprache, Textart, Empfänger, Länge, Tonfall. Bei einer Überarbeitung: den Originaltext vollständig lesen und alle Fakten, Namen, Zahlen festhalten. Beim Überarbeiten darf keine Information verloren gehen oder dazukommen.
2. **Entwurf schreiben** nach den Kernregeln unten.
3. **Automatisch prüfen:** Text in eine Datei schreiben und `python scripts/check_text.py <datei>` ausführen. Das Skript findet Wortlisten, Floskeln, Formatierung, Striche, Platzhalter und gleichförmige Satzlängen.
4. **Manuell prüfen**, was kein Skript findet: Dreierlisten, negative Parallelismen über mehrere Sätze, aufgeblasene Bedeutung in eigenen Worten, vage Verbindungen, Schablonen-Schluss, Synonym-Karussell. Die Checkliste unten durchgehen.
5. **Überarbeiten** und Schritt 3 wiederholen, bis das Skript nichts Relevantes mehr meldet. Nicht jeder Treffer ist ein Fehler (z. B. „landscape“ für eine echte Landschaft, ein wörtliches Zitat). Treffer bewerten, nicht blind löschen.
6. **Ausgeben:** Nur den fertigen Text, ohne Einleitung wie „Hier ist dein Text“. Danach, falls sinnvoll, eine kurze Notiz (max. 3 Zeilen), was geändert wurde oder wo Fakten fehlen.

## Kernregeln

**Inhalt**
- Konkrete Fakten statt Deutungen. Keine Sätze, die einem Detail „Bedeutung“, „Vermächtnis“ oder einen „Beitrag zu größeren Trends“ zuschreiben.
- Beziehungen klar benennen („leitete“, „schrieb für“), nicht „in Verbindung mit“ / „associated with“.
- Keine vagen Autoritäten („Experten meinen“, „Kritiker argumentieren“). Namen nennen oder weglassen.
- Nicht aufzählen, *wo* über etwas berichtet wurde, sondern *was* berichtet wurde.
- Kein Schluss mit „Trotz … steht vor Herausforderungen“ und keinem versöhnlichen Ausblick.
- Keine Werbesprache (atemberaubend, reiches Erbe, im Herzen von, nestled, vibrant).
- Keine Kommentare an den Leser („Es ist wichtig zu beachten“, „sollte als … verstanden werden, nicht als …“).
- Was du nicht weißt, schreibst du nicht. Keine Sätze über fehlende Informationen.

**Sprache**
- „ist“, „hat“, „gibt es“ benutzen statt „dient als“, „fungiert als“, „verfügt über“, „serves as“, „boasts“.
- Keine „nicht nur …, sondern auch“-, „nicht X, sondern Y“- oder „eher Y als X“-Konstruktionen, außer jemand hat X wirklich behauptet.
- Keine Dreierlisten aus Gewohnheit. So viele Punkte, wie es gibt.
- Keine Partizipsätze am Satzende, die eine Deutung anhängen („…, was seine Bedeutung unterstreicht“, „…, highlighting …“).
- Übergangswörter (darüber hinaus, zusätzlich, ferner, Additionally, Moreover) fast immer streichen.
- Kein „Zusammenfassend“, „Abschließend“, „Fazit“, „In conclusion“. Aufhören, wenn alles gesagt ist.
- Einen Begriff wählen und dabei bleiben, statt Synonyme durchzuwechseln.
- Einfache Wörter: „schrieb“ statt „verfasste“, „nutzte“ statt „bediente sich“, *used* statt *utilized*.
- KI-Vokabular meiden (Liste in `references/patterns.md`, Abschnitt 3): delve, tapestry, testament, pivotal, crucial, showcase, foster, leverage, multifaceted, unterstreichen, vielschichtig, maßgeblich, Meilenstein …

**Form**
- Fließtext statt Listen, wenn der Inhalt ein Gedankengang ist. Listen nur, wenn der Inhalt wirklich eine Liste ist.
- Kein Fettdruck im Fließtext, keine Emojis, keine Trennlinien, keine „**Begriff:** Erklärung“-Listen.
- Überschriften nur bei längeren Texten, einteilig, normale Groß-/Kleinschreibung („Auszeichnungen“, nicht „Awards And Recognition“).
- Anführungszeichen passend zur Sprache: Deutsch „…“, Englisch gerade "…" oder wie im Zielmedium üblich. Keine englischen “…” in deutschen Texten.
- Gedankenstriche sparsam (höchstens einer pro Absatz). Aber nicht ins Gegenteil kippen: eine natürliche Mischung aus Komma, Klammer, Doppelpunkt und Semikolon verwenden.
- Markdown nur, wenn das Zielmedium es darstellt. E-Mails, Briefe, Wiki-Texte, Formulare bekommen reinen Text bzw. die passende Syntax.
- Satzlängen mischen: kurze und lange Sätze, nicht alle im gleichen 8–20-Wörter-Raster.

**Chat-Reste**
- Nie: „Ich hoffe, das hilft“, „Natürlich!“, „Möchten Sie, dass ich …“, „Hier ist …“, „Als KI …“, Wissensstand-Hinweise.
- Briefformeln nur, wenn der Text wirklich ein Brief ist, und dann so, wie ein Mensch sie schreibt (nicht „Ich hoffe, diese Nachricht erreicht Sie wohlauf“).
- Keine Platzhalter wie `[Name]` stehen lassen. Fehlt eine Angabe, den User fragen oder in der Notiz nach dem Text darauf hinweisen.

**Quellen**
- Nie eine Quelle, URL, ISBN, DOI, Seitenzahl oder ein Zitat erfinden. Ohne echte, geprüfte Quelle: keine angeben und das in der Notiz sagen.
- Links ohne Tracking-Parameter (`utm_source=chatgpt.com` usw.).

## Nicht überkorrigieren

Ein Text ohne KI-Muster ist nicht automatisch ein guter Text. Diese Dinge sind **keine** Anzeichen und dürfen bleiben: korrekte Grammatik, gehobener Stil (solange er nicht aus den Listenwörtern besteht), einzelne Übergangswörter, ein einzelner Gedankenstrich, Mischung aus locker und förmlich. Wenn der User einen bestimmten Stil vorgibt (z. B. Werbetext, Liste, Fettdruck), hat sein Wunsch Vorrang. Dann nur die Muster entfernen, die dem nicht widersprechen, und kurz sagen, welche Muster absichtlich bleiben.

Menschliche Texte haben: einfache Ist/Hat-Sätze, klare Festlegungen („der Erste“, „der Einzige“), gelegentliche Weichmacher („meist“, „vielleicht“), konkrete Zahlen, Namen und Orte, unregelmäßigen Rhythmus.

## Checkliste vor der Ausgabe

- [ ] Skript gelaufen, alle relevanten Treffer behoben
- [ ] Keine Dreierliste aus Gewohnheit
- [ ] Kein „nicht nur … sondern“ / „nicht X, sondern Y“ / „eher Y als X“
- [ ] Kein Satz, der Bedeutung, Vermächtnis oder Trends behauptet
- [ ] Keine vagen Verbindungen oder Autoritäten
- [ ] Kein Schluss-Absatz mit Zusammenfassung, Herausforderungen oder Ausblick
- [ ] Kein Synonym-Karussell
- [ ] Alle Fakten aus dem Original noch da, keine neuen erfunden
- [ ] Keine Platzhalter, keine erfundenen Quellen
- [ ] Ausgabe beginnt direkt mit dem Text

## Beispiel

**Vorher (KI):**
> Die Bäckerei Müller, eingebettet im Herzen der Altstadt, dient seit 1952 als lebendiges Zeugnis traditioneller Handwerkskunst. Sie bietet nicht nur Brot, sondern auch ein Stück Heimat – und unterstreicht damit ihre zentrale Rolle in der Gemeinschaft. Darüber hinaus wurde sie in regionalen Medien vorgestellt. Trotz wachsender Konkurrenz durch Discounter blickt sie optimistisch in die Zukunft.

**Nachher:**
> Die Bäckerei Müller in der Altstadt gibt es seit 1952. Die Konkurrenz durch Discounter wächst. Regionale Zeitungen haben über den Betrieb berichtet.

Notiz: Der Text ist kürzer, weil das Original kaum Fakten enthält. Mit Angaben wie Gründer, Spezialitäten oder Inhalt der Zeitungsberichte wird er lebendiger.

Im Nachher steht nur, was im Original wirklich behauptet wurde. Floskeln ohne Inhalt („Stück Heimat“, „optimistisch in die Zukunft“) fallen weg. Fehlen Fakten, nicht erfinden, sondern nachfragen oder in der Notiz darauf hinweisen.
