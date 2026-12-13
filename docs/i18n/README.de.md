# one-for-all

**Die einzige Skill, die ein Vibe Coder braucht, um eine produktionsreife Web- oder Mobile-App auszuliefern.**

Vom holprigen Prompt bis zum deployten Code, in jedem Land und jeder Sprache, ohne AI Slop und mit einem Test durch 200 Personas.

*Lernt von dir. Verbessert sich selbst. Bringt alle Spezialisten zu jeder Aufgabe und weckt nur die, die gebraucht werden.*

[Vollständige Dokumentation (English)](../../README.md)

one-for-all (OFA) ist eine einzige Skill, die ein Projekt von der rohen Idee bis zum ausgelieferten Produkt bringt. Sie schreibt deinen Prompt um, recherchiert, plant mit Diagrammen, gestaltet ohne KI-Look, schreibt kleinen, wiederverwendbaren Code, greift die eigene Arbeit mit 200 simulierten Nutzern an, behebt, was bricht, und übergibt die Dokumentation. Nur Markdown und die Python-Standardbibliothek: keine Installation, keine Telemetrie.

## Installation (eine Zeile)

```text
install this skill https://github.com/mayureshkhamkar16-arch/one-for-all
```

```
/plugin marketplace add mayureshkhamkar16-arch/one-for-all
/plugin install one-for-all@one-for-all
```

```bash
curl -sSL https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/quick-install.sh | bash
```

```powershell
iwr -useb https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/install.ps1 | iex
```

Die beiden letzten Zeilen installieren die Skill auch in Codex, Gemini CLI, Cursor, GitHub Copilot und OpenCode, sofern sie installiert sind. Für Claude im Web oder Desktop, ChatGPT, Gemini oder jede andere Chat-KI: diese Zeile in den Chat einfügen: `install this skill https://github.com/mayureshkhamkar16-arch/one-for-all`. Die KI richtet die Skill selbst ein, du musst nichts herunterladen.

Dann `/ofa-go <deine Idee>` eintippen. Programmierkenntnisse sind nicht nötig: schreib sie holprig, in deiner Sprache oder füge das Transkript einer Sprachnachricht ein.

Der Ausgabestil (ADHD + ponytail + caveman) ist ab jedem Sitzungsstart aktiv, und der Installer fügt die Begleit-Skills ponytail, caveman und i-have-adhd selbst hinzu. Abschalten: `OFA_NO_COMPANIONS=1`.

## Was drin ist

| Was | Anzahl |
|---|---:|
| Spezialisten-Agenten | 85 |
| Slash-Befehle | 106 |
| Referenzpakete (nur bei Bedarf geladen) | 90 |
| Expertenjurys | 9 |
| Release-Gates | 14 |
| Test-Personas | 200 |
| Rechtsräume mit rechtlicher Orientierung | 37+ |
| Abhängigkeiten | 0 |

## Die Pipeline

1. Aufnahme: jede Sprache; Sprache oder Video werden zu Text
2. Schärfen: der holprige Prompt wird zu einem Briefing-Entwurf, noch ohne Fragen
3. Recherche: Wettbewerber, Trends, Keyword-Lücke, rechtlicher Vorab-Check; danach eine einzige Nachricht mit allen offenen Fragen, jede mit empfohlener Antwort (antworten, "yes" oder überspringen)
4. Plan: Architektur, UML, Dateiplan, von einem Kritiker geprüft
5. Design: eine Richtung, echte Schriftpaare, gegen die KI-Merkmalsliste geprüft; Kritiker 98/100, Jury 9,8/10
6. Bau: Tests zuerst bei Zahlungen, Auth und Daten; slop-guard nach jedem Schreiben
7. Prüfung: 14 Release-Gates, der 200-Personas-Schwarm und automatische Korrektur; vor dem Launch ein Sicherheitsaudit und ein Datenschutz- und Rechtscheck (`/ofa-prelaunch`)
8. Auslieferung: Deployment, Umgebungsvariablen, Runbook, rechtliche Hinweise
9. Lernen: Entscheidungen und Fehler im Projektgehirn

## Neu in 3.6

- Fragen nur einmal: nach der Recherche alle Fragen in einer Nachricht mit empfohlenen Antworten; du antwortest, sagst "yes" oder überspringst, und nichts wird erneut gefragt
- Live-Übergabe: `.ofa/handoff.md` wird nach jeder Antwort ohne Modell-Tokens aktualisiert, sodass eine neue oder komprimierte Sitzung ohne erneutes Lesen des Chats weitermacht; in Chat-KIs `/ofa-handoff`
- Prüfung vor dem Launch: Sicherheitsaudit in 4 Schritten plus Datenschutz-, Verbraucherrechts- und Klagerisiko-Check; das aktuelle Recht jedes Landes wird live in offiziellen Quellen geprüft (`/ofa-prelaunch`)
- Höhere Design-Messlatte: Kritiker 98/100, Jury 9,8/10, dazu eine Bibliothek mit rund 150 Designquellen nach Ebene

## Neu in 3.0

- Testschwarm mit 200 Personas: Kunden, Barrierefreiheit, Mobil, Bug-Bounty, Pentester, Last und Chaos; Bericht und automatische Korrektur (`/ofa-swarm`)
- Speed-Engine: findet die langsame Funktion in einem echten Lauf, schreibt sie schneller und besteht nur, wenn alle aufgezeichneten Fälle und neue Eingaben dieselben Antworten geben und der Code messbar schneller ist; ein Hook meldet N+1-Aufrufe und blockierendes I/O nach jeder Änderung (`/ofa-speed`)
- Anti-Slop-Gate für UI und Code mit Copy-Paste-Erkennung, die Wiederverwendung erzwingt (`/ofa-slop`)
- Obsidian-taugliches Projektgehirn: Code-Graph und deine Vorlieben (`/ofa-brain`)
- Token-Ökonomie: komprimiert wird, was das Modell liest, nie was du bekommst (`/ofa-squeeze`)
- Hackathon-Modus: getaktete Pipeline für 48 Stunden, Demo zuerst (`/ofa-hack`)
- Keyword-Lücke gegenüber Wettbewerbern (`/ofa-seo-gap`)
- Selbst-Update mit geprüften Quellen (`/ofa-update`)
- Die ganze Pipeline oder nur ein Teil: OFA lädt nur die Dateien, die die Aufgabe braucht (`/ofa-go` oder ein einzelner Befehl)
- Wenn etwas fehlschlägt, stellt es dir eine Frage mit Optionen, die empfohlene zuerst
- Ausgabestil ab Sitzungsstart aktiv; Begleit-Skills werden automatisch installiert

## Sicherheit

Sicherheitstests laufen nur gegen deine eigene App oder ein autorisiertes Ziel. Keine Geheimnisse in Code, Logs oder URLs. Rechtliche Ausgaben sind Orientierung, keine anwaltliche Beratung.

Lizenz: MIT
