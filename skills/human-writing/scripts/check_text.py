#!/usr/bin/env python3
"""Scan a text for typical AI-writing patterns (English + German).

Usage:
    python check_text.py FILE        # or
    echo "text" | python check_text.py -

Prints each hit with line number, category and the pattern section in
references/patterns.md. Exit code 0 = clean, 1 = hits found.
Only catches patterns that can be found by regex. Structural patterns
(rule of three, negative parallelisms over several sentences, inflated
significance in your own words) still need a manual read.
"""
import re
import sys

# (section, label, regex). All regexes are case-insensitive.
PATTERNS = [
    # 1 content
    ("1.1", "Bedeutung aufblasen", r"\b(stands? as|serves? as a (testament|reminder)|is a testament|testament to|pivotal (role|moment)|crucial role|vital role|key turning point|evolving landscape|focal point|indelible mark|deeply rooted|setting the stage for|reflects? (the )?broader|represents? a (significant )?shift|enduring legacy|lasting legacy)\b"),
    ("1.1", "Bedeutung aufblasen", r"\b(dient( \w+){0,4} als|steht als|(lebendiges |eindrucksvolles )?Zeugnis \w+|(wichtige|bedeutende|zentrale|entscheidende|tragende) Rolle|unterstreicht (seine|ihre|die) Bedeutung|hinterlässt (einen )?bleibenden Eindruck|Schlüsselmoment|Wendepunkt|tief verwurzelt|unerschütterlich\w*|bleibendes Vermächtnis|tiefes Erbe)\b"),
    ("1.2", "Debatten geprägt", r"\b(shaped (the )?(conversations?|discussions?|debates?)|prompted broader|sparked (a )?(broader )?(debate|discussion)|raising (philosophical )?questions about)\b"),
    ("1.2", "Debatten geprägt", r"\b(Debatten? (über|um) .{0,40}(ausgelöst|geprägt|angestoßen)|regt zum Nachdenken)\b"),
    ("1.3", "Medienpräsenz betonen", r"\b(featured in|profiled in|independent coverage|(local|regional|national) (media|press) (outlets|coverage)|trade publications|extensively documented|prominent media outlets)\b"),
    ("1.3", "Medienpräsenz betonen", r"\b(überregionale Medien|in (zahlreichen|renommierten|regionalen|überregionalen|nationalen) Medien|Fachmedien berichteten|in .{0,30}Medien vorgestellt)\b"),
    ("1.4", "Register/Datenbank-Floskel", r"\b((records?|databases?|listings?|filings?) (identify|identifies|list|lists|describe)|was identified (by .{0,30})?as|professional profile lists)\b"),
    ("1.5", "Online-Präsenz", r"\b(maintains? an? (active|strong) (social media |digital |online )?presence|social media presence|digitale Präsenz|in den sozialen Medien präsent)\b"),
    ("1.6", "Oberflächliche Analyse (-ing am Satzende)", r",\s+(highlighting|underscoring|emphasizing|ensuring|reflecting|symbolizing|contributing to|fostering|cultivating|showcasing|enhancing|solidifying|demonstrating)\b"),
    ("1.6", "Oberflächliche Analyse (Partizip I / was … unterstreicht)", r"(\b(gewährleistend|hervorhebend|betonend|widerspiegelnd|unterstreichend)\b|,\s*was (die|den|das|seine|ihre) .{0,40}(unterstreicht|verdeutlicht|widerspiegelt|hervorhebt))"),
    ("1.6", "Oberflächliche Analyse", r"\b(valuable insights|resonates? with|aligns? with)\b"),
    ("1.7", "Vage Verbindung", r"\b(in connection with|in association with|(is|was|became|been) associated with|in Verbindung mit|im Zusammenhang mit)\b"),
    ("1.8", "Vage Autorität", r"\b(industry reports|observers have|experts (argue|say|believe)|some critics argue|several (sources|publications)|described in scholarship|Branchenberichte|Beobachter haben|Experten (meinen|sind sich einig)|einige Kritiker|mehrere Quellen)\b"),
    ("1.9", "Herausforderungen-Schablone", r"\b(despite (its|these|this|their) .{0,40}challenges|faces (several|numerous|many) challenges|future outlook|continues to evolve|trotz (seiner|ihrer|dieser) .{0,40}(steht|stehen) .{0,30}Herausforderungen|Zukunftsaussichten|blickt .{0,20}(optimistisch|zuversichtlich) in die Zukunft|entwickelt sich stetig weiter)\b"),
    ("1.10", "Überschrift X und Y / Awards and recognition", r"^#*\s*(awards and recognition|recognition and awards|challenges and legacy|legacy and impact|Auszeichnungen und Anerkennung)\s*$"),
    ("1.11", "Werbesprache", r"\b(boasts an?|nestled|in the heart of|breathtaking|must-visit|must-see|rich (cultural )?(heritage|history|tapestry)|natural beauty|groundbreaking|diverse array|commitment to excellence|reiche[snr]? (kulturelle[snr]? )?(Erbe|Geschichte)|atemberaubend\w*|unbedingt (besuchen|sehen)|natürliche Schönheit|eingebettet (in|im|zwischen)|im Herzen (von|der|des)|bahnbrechend\w*|kulturelle[rn]? Teppich)\b"),
    ("1.12", "Eigener Kommentar", r"\b(it is (important|worth|crucial) (to note|noting|to remember|to consider)|it'?s worth noting|no discussion .{0,30} would be complete|es ist (wichtig|bemerkenswert|erwähnenswert)|keine Diskussion wäre vollständig)\b"),
    # 2 language
    ("2.1", "Kopula-Ersatz", r"\b(serves as|stands as|functions as|operates as|fungiert als|stellt .{0,30} dar)\b"),
    ("2.2", "Negativer Parallelismus", r"\b(not (only|just|merely) .{1,80}?,? but( also)?|it'?s not .{1,60}?, it'?s|isn'?t just .{1,60}?[—–-]|rather than (simply|merely|just)|nicht nur .{1,80}?, sondern( auch)?|es geht nicht (nur )?um .{1,60}?, sondern|vielmehr)\b"),
    ("2.3", "Trikolon (sowohl … als auch … und)", r"\bsowohl .{1,40} als auch .{1,40} und\b"),
    ("2.4", "Falsche Erweiterung (from … to / von … bis)", r"\b(from [a-z]+ [a-z]+ to [a-z]+ [a-z]+|von [a-zäöüß]+ [A-ZÄÖÜa-zäöüß]+ bis (hin )?zu)\b"),
    ("2.5", "Übergangswort am Satzanfang", r"(^|[.!?]\s+)(Additionally|Moreover|Furthermore|Notably|Consequently|Darüber hinaus|Zusätzlich|Ferner|Des Weiteren)\b"),
    ("2.6", "Zusammenfassung / Fazit", r"(^|[.!?]\s+|^#+\s*)(In summary|In conclusion|Overall|Ultimately|Zusammenfassend|Abschließend|Insgesamt|Alles in allem|Fazit)\b"),
    ("2.8", "Quellenlage-/Einordnungshinweis", r"\b(specific details are (limited|scarce)|not widely (available|documented|disclosed)|in the (provided|available) sources|based on (the )?available information|should be (treated|understood|read) as .{1,60} rather than|does not by itself establish|should not be confused with|Details sind (begrenzt|rar)|nicht (allgemein|öffentlich) (verfügbar|dokumentiert)|in den (verfügbaren|bereitgestellten) Quellen|basierend auf (den )?verfügbaren Informationen|belegt für sich genommen nicht|nicht zu verwechseln mit)\b"),
    # 3 vocabulary
    ("3", "KI-Vokabular (EN)", r"\b(delve[sd]?|delving|tapestry|testament|underscor(e|es|ed|ing)|pivotal|meticulous(ly)?|intricate|intricacies|interplay|bolster(ed|s)?|garner(ed|s)?|showcas(e|es|ed|ing)|vibrant|fostering|foster(s|ed)?|crucial|robust|deep dive|multifaceted|leverag(e|es|ed|ing)|enduring|seamless(ly)?|realm|landscape)\b"),
    ("3", "KI-Vokabular (DE)", r"\b(vielschichtig\w*|facettenreich\w*|nahtlos\w*|wegweisend\w*|maßgeblich\w*|unterstreich\w*|unterstrich\w*|beleuchte[tn]?|eintauchen|Meilenstein\w*|pulsierend\w*|lebendige[snrm]?|ganzheitlich\w*|Geflecht|Teppich)\b"),
    # 4 formatting
    ("4.1", "Fettdruck (Markdown)", r"\*\*[^*\n]+\*\*"),
    ("4.2", "Liste mit fetter Mini-Überschrift", r"^\s*([-*•]|\d+\.)\s+\*\*[^*]+:?\*\*:?"),
    ("4.3", "Trennlinie", r"^\s*(---+|\*\*\*+|___+)\s*$"),
    ("4.4", "Emoji", "[\U0001F300-\U0001FAFF☀-➿⭐✅❌]"),
    ("4.7", "Geviertstrich (—)", "—"),
    ("4.8", "Markdown-Überschrift/Link", r"(^#{1,6}\s|\[[^\]]+\]\(https?://)"),
    # 5 chat leftovers
    ("5.1", "Chat-Floskel", r"\b(I hope this helps|Certainly!|Of course!|You'?re absolutely right|Would you like (me )?to|is there anything else|let me know if|here is an? |Ich hoffe, (das|dies) hilft|Natürlich!|Sicherlich!|Möchten Sie, dass ich|Gibt es noch etwas|Lassen Sie (mich|es mich) wissen|Hier ist (ein|eine|der|die|das) )"),
    ("5.2", "Briefformel", r"(I hope this (message|email) finds you well|I am writing to|Thank you for your (time|consideration)|Ich hoffe, (diese Nachricht|diese E-Mail) erreicht Sie|Ich schreibe Ihnen, um|Vielen Dank für Ihre (Zeit|Überlegung))"),
    ("5.3", "Wissensstand-Hinweis", r"\b(as of my last (knowledge|training) update|up to my last training|Stand meines letzten|bis zu meinem letzten Update)\b"),
    ("5.4", "Selbstbezug als KI", r"\b(as an AI( language model)?|as a large language model|als (KI|KI-Sprachmodell|Sprachmodell))\b"),
    ("5.5", "Platzhalter", r"(\[(Name|Datum|Date|Firma|Company|Your Name|Ihr Name|Ort|Insert[^\]]*)\]|\b20\d\d-(xx|XX)-(xx|XX)\b|INSERT_\w+|example\.com)"),
    ("5.6", "Interner Chatbot-Rest", r"(oaicite|contentReference\[|turn\d+search\d+|Gehe zu Suche Nr|↩)"),
    # 6 sources
    ("6.5", "Tracking-Parameter", r"(utm_source=(chatgpt\.com|openai|copilot\.com)|referrer=grok\.com)"),
]

COMPILED = [(s, l, re.compile(p, re.IGNORECASE | re.MULTILINE)) for s, l, p in PATTERNS]


def scan(text):
    hits = []
    lines = text.split("\n")
    for sec, label, rx in COMPILED:
        for m in rx.finditer(text):
            line_no = text.count("\n", 0, m.start()) + 1
            snippet = m.group(0).strip()
            hits.append((line_no, sec, label, snippet[:80]))
    # English curly quotes. “ is the correct German closing quote after „, so skip those.
    for m in re.finditer("[\u201C\u201D]", text):
        before = text[:m.start()]
        if m.group(0) == "\u201C" and before.rfind("\u201E") > before.rfind("\u201C"):
            continue
        hits.append((text.count("\n", 0, m.start()) + 1, "4.6", "Englische Anführungszeichen", m.group(0)))
    # dash density: more than 1 em/en dash per 150 words in running text
    words = len(text.split())
    dashes = text.count("—") + len(re.findall(r"\s–\s", text))
    if words and dashes / max(words, 1) > 1 / 150:
        hits.append((0, "4.7", "Viele Gedankenstriche", f"{dashes} Striche auf {words} Wörter"))
    # sentence-length uniformity (GPT-6 style 8-20 word grid)
    sents = [s for s in re.split(r"(?<=[.!?])\s+", text) if len(s.split()) > 2]
    if len(sents) >= 8:
        lens = [len(s.split()) for s in sents]
        mean = sum(lens) / len(lens)
        sd = (sum((x - mean) ** 2 for x in lens) / len(lens)) ** 0.5
        if sd < 3.5:
            hits.append((0, "9", "Satzlängen zu gleichförmig", f"Ø {mean:.1f} Wörter, Streuung {sd:.1f}"))
    return sorted(hits)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    src = sys.argv[1]
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    hits = scan(text)
    if not hits:
        print("OK: keine automatisch erkennbaren Muster gefunden.")
        sys.exit(0)
    print(f"{len(hits)} Treffer:")
    for line_no, sec, label, snip in hits:
        where = f"Z.{line_no}" if line_no else "gesamt"
        print(f"  {where:>7}  [{sec}] {label}: {snip}")
    sys.exit(1)


if __name__ == "__main__":
    main()
