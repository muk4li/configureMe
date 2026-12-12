# Ausführbares lokales Backlog

Nur die betroffenen Aufgabenabschnitte lesen. Abgeschlossene Details und historische Prüfnachweise bleiben über feste Git-Links erhalten; offene Kriterien, Sicherheits-/Vertriebsfreigaben und Abhängigkeiten bleiben hier.

Stand: 2026-11-15. Stabile IDs, keine Umnummerierung. Status: **Backlog**, **Ready**, **In Progress**, **Blocked**, **Done**. Ready heißt ausführbar im beschriebenen Umfang, nicht freigegeben für echte Installationen/Secrets/Deployment. Blockierte Teilaufgaben nicht durch ungeprüfte Annahmen entsperren. Abhängigkeiten auf fremde Repos sind nur Vorschläge; dort wurden keine Backlogs verändert. Definition of Done: [AGENTS.md](AGENTS.md).

Priorität: P0 blockiert die betroffene Sicherheits-/Distributionsfreigabe; P1 wesentliche Stabilität/Nachweise; P2 kontrollierter Ausbau; P3 Zukunft. Kein P0 behauptet einen laufenden Angriff. Herkunft aller AF-Befunde: [Initialaudit](docs/audits/initial-audit.md). CM-011/012/013/014/023/024/025 bleiben hinter ihren Freigaben. PD-001..004 autorisieren A/B für öffentliche Planung; keine produktive Distribution.

| ID | Priorität | Status | Phase | Titel |
| --- | --- | --- | --- | --- |
| [CM-001](#cm-001) | P0 | Ready | CM-2 | Unabhängige Release-Vertrauenskette und Distributionsgate |
| [CM-002](#cm-002) | P1 | Ready | CM-1 | Clean-Checkout-Docker- und Env-Voraussetzungen reparieren |
| [CM-003](#cm-003) | P1 | Ready | CM-3 | F-07-Vertrag mit Datenowner abstimmen |
| [CM-004](#cm-004) | P1 | In Progress | CM-1 | Web-Qualitätsgates und echte Testzählung ergänzen |
| [CM-005](#cm-005) | P1 | Blocked | CM-2 | Vollständige Windows-Server-2022-Abnahme belegen |
| [CM-006](#cm-006) | P1 | In Progress | CM-1 | Dateihandoff und lokale Angreifergrenze härten |
| [CM-007](#cm-007) | P2 | Ready | CM-1 | Session-Widerruf und Allowlist-Lebenszyklus entscheiden |
| [CM-008](#cm-008) | P2 | Ready | CM-1 | Web-Fehlerfälle und OAuth-Byteprüfung korrigieren |
| [CM-009](#cm-009) | P1 | Ready | CM-1 | Trust- und Installermodus in der UI korrekt benennen |
| [CM-010](#cm-010) | P1 | In Progress | CM-2 | Aufgelöste Installer- und Build-Provenienz erfassen |
| [CM-011](#cm-011) | P2 | Blocked | CM-3 | Versionierten Profiladapter implementieren |
| [CM-012](#cm-012) | P2 | Blocked | CM-3 | Read-only GitHub-Provider erst nach Vertrag bauen |
| [CM-013](#cm-013) | P2 | Blocked | CM-4 | Eigenständigen Betriebs-/Integrationsvertrag vorbereiten |
| [CM-014](#cm-014) | P3 | Blocked | CM-5 | Späteren Gerätezugangsvertrag nur als Vorschlag vorbereiten |
| [CM-015](#cm-015) | P1 | Done | CM-0 | Engineering-Baseline und Initialaudit reviewfähig erstellen |
| [CM-016](#cm-016) | P1 | Done | CM-1 | Engine-Cache-Publikation nebenläufigkeitssicher machen |
| [CM-017](#cm-017) | P1 | Done | CM-1 | Public-first-Produktvertrag und Architektur dokumentieren |
| [CM-018](#cm-018) | P1 | Done | CM-1 | Öffentlicher Windows-Konfigurator und Katalog |
| [CM-019](#cm-019) | P1 | Done | CM-1 | Deterministische Mehrprofil-/Abhängigkeitsauflösung |
| [CM-020](#cm-020) | P1 | Done | CM-1 | Sitzungsspeicherung und explizite Overrides |
| [CM-021](#cm-021) | P1 | Done | CM-1 | Begrenzte anonyme serverseitige Planvalidierung |
| [CM-022](#cm-022) | P1 | Done | CM-1 | Isolierte Preview und Web-/Browser-CI |
| [CM-023](#cm-023) | P1 | Blocked | CM-3 | Snapshotvertrag akzeptieren und offline importieren |
| [CM-024](#cm-024) | P1 | Blocked | CM-2 | Sichere öffentliche Setup-Downloadintegration |
| [CM-025](#cm-025) | P1 | Blocked | CM-2 | Windows-Matrix und lokale Planübergabe nachweisen |
| [CM-026](#cm-026) | P1 | Done | CM-1 | UX-Runde 1: Auswahl, Targetfilter und Layout konsistent machen |
| [CM-027](#cm-027) | P0 | Done | CM-1 | ZIP-Determinismus und CI-Baseline |
| [CM-028](#cm-028) | P1 | Done | CM-1 | Gemeinsamen lokalen Setup-Plan-Vertrag v1 implementieren |
| [CM-029](#cm-029) | P1 | Done | CM-1 | Servervalidierten Setup-JSON-Export anbinden |
| [CM-030](#cm-030) | P1 | Done | CM-1 | Nativen Snapshotimport und sicheren Dry-Run ergänzen |
| [CM-031](#cm-031) | P1 | Done | CM-1 | Gemeinsame Contractfixtures und Integrationsnachweise |
| [CM-032](#cm-032) | P1 | Done | CM-1 | Windows-v1-Baseline nach PR #12 synchronisieren |
| [CM-033](#cm-033) | P1 | Done | CM-1 | Importierten Ausführungsvertrag ohne Aktivierung vorbereiten |
| [CM-034](#cm-034) | P1 | Done | CM-1 | Windows-11-Previewadapter ohne Registrierung vorbereiten |
| [CM-035](#cm-035) | P1 | Done | CM-1 | Öffentliche Snapshot-Vertragsgrenzen synthetisch absichern |
| [CM-036](#cm-036) | P1 | Done | CM-1 | Verifizierte Installerdatei bis zum Prozessende sperren |
| [CM-037](#cm-037) | P1 | Done | CM-1 | Geprüfte Installerbytes und Quellen im Bericht erhalten |
| [CM-038](#cm-038) | P1 | Done | CM-1 | Release-Vertrauensplan und ausführbare Zielsystemmatrix vorbereiten |
| [CM-039](#cm-039) | P1 | Done | CM-1 | Legacy-Downloadfehler und Installermodus verständlich anzeigen |
| [CM-040](#cm-040) | P1 | Done | CM-1 | OAuth-Statevergleich gegen UTF8-Längenfehler härten |
| [CM-041](#cm-041) | P1 | In Progress | CM-1 | Fehlende Docker-Checkoutdateien bereitstellen |
| [CM-042](#cm-042) | P1 | Done | CM-6 | Linux-/Ubuntu-Provisionierung über lokalen Runner (huu-server-01) |
| [CM-043](#cm-043) | P1 | Done | CM-6 | Linux-Runner/Plan als geprüftes Bundle aus lokalem Portal |
| [CM-044](#cm-044) | P1 | Blocked | CM-6 | Portalzugang aus Ubuntu-VM über kontrollierten LAN-Pfad |
| [CM-046](#cm-046) | P1 | In Progress | CM-6 | Public Manjaro planning and local read-only comparison |
| [CM-047](#cm-047) | P1 | In Progress | CM-6 | Manjaro idempotent local setup and Node versions |
| [CM-048](#cm-048) | P1 | In Progress | CM-4 | Public hosting readiness (configureme.htbui.de proposed) |
| [CM-049](#cm-049) | P2 | Backlog | CM-4 | authentik OIDC and user-scoped sessions |
| [CM-050](#cm-050) | P2 | Backlog | CM-3 | Personal profiles, settings and device inventory |
| [CM-051](#cm-051) | P3 | Blocked | CM-5 | Trusted-network functions (authentik + Tailscale) |

## CM-001

**Unabhängige Release-Vertrauenskette und Distributionsgate** — P0; Status: **Ready**; Komponente: Release/Supply Chain; Phase: [CM-2](ROADMAP.md#cm-2).

- Beschreibung: Trust-Anchor-/Signer-Optionen und Freigabegate vorbereiten; keine realen Schlüsseloperationen im Rahmen dieses Backlogs automatisch ausführen. Unsigned Entwicklungsartefakte bis zur bewussten Freigabe getrennt halten.
- Technische Evidenz: AF-001: eigene Dokumentation und Packaging kennzeichnen EXE/ZIP als unsigniert; Hashsidecar wird mit dem Download ausgeliefert.
- Dateien/Module: scripts/New-SetupReleasePackage.ps1; scripts/New-WindowsServer2022QuickSetup.ps1; Windows SECURITY.md; CI
- Abhängigkeiten/Freigaben: Eigentümerentscheidung zu Identität/Trust-Anchor vor Signer-/Credential-Einsatz; CM-006/CM-010 für belastbare Freigabe.
- Akzeptanzkriterien: Optionen mit Bedrohungsmodell reviewbar; zugelassene Distribution prüft unabhängige Herkunft und verweigert fehlende/falsche Signatur; Entwicklung bleibt explizit unsigned.
- Verifikation: Synthetische falsche/fehlende Signaturen, ersetzte/manipulierte Pakete und Ablauf-/Rotationfälle; reale Signierung erst separat autorisiert.

## CM-002

**Clean-Checkout-Docker- und Env-Voraussetzungen reparieren** — P1; Status: **Ready**; Komponente: Web/Packaging; Phase: [CM-1](ROADMAP.md#cm-1).

- Beschreibung: Fehlende öffentliche Assets-/COPY-Voraussetzung und dokumentierte Env-Vorlage mit kleinster Änderung korrigieren; keinen Betriebsdienst starten.
- Technische Evidenz: AF-002: Dockerfile COPY /app/public, aber public und .env.example sind im Git-Baum nicht vorhanden.
- Dateien/Module: Dockerfile; .dockerignore; .gitignore; docs/deployment.md; README.md
- Abhängigkeiten/Freigaben: Keine; keine realen OAuth-Werte benötigt.
- Akzeptanzkriterien: Build aus sauberem Git-Kontext funktioniert; sichere wertfreie Env-Vorlage tatsächlich vorhanden oder Anleitung konsistent; kein Secret im Kontext.
- Verifikation: Clean-Checkout-Build/Start mit synthetischen Variablen, Health/Profiles-Fehlerfälle; Containerbetrieb nicht mit öffentlichem Deployment verwechseln.

## CM-003

**F-07-Vertrag mit Datenowner abstimmen** — P1; Status: **Ready**; Komponente: Konfigurationsvertrag; Phase: [CM-3](ROADMAP.md#cm-3).

- Beschreibung: Den vorhandenen Proposed-Adaptervorschlag reviewen: Schemaidentitäten, Zielworkflow/Plattform, IDs, Optionen, Snapshots und Ablehnung festlegen; noch keinen Provider implementieren.
- Technische Evidenz: AF-003: sechs lokale und fünf Datenrepo-Profile gegenseitig abgelehnt; Centrality F-07 erneut bestätigt.
- Dateien/Module: docs/integrations/configuration-contract-proposal.md; src/lib/profiles.ts; schemas/; Datenowner-Verweise
- Abhängigkeiten/Freigaben: Datenowner/Eigentümerreview; Centrality ADR-002 und D-007 sind weiterhin Proposed.
- Akzeptanzkriterien: Eine explizite dokumentierte Entscheidung mit Besitzer, Versionen, Mapping und atomarer Fehlersemantik; getrennte Folgeaufträge für beide Repos.
- Verifikation: Commitgebundene positive/negative Produzenten-/Konsumentenfixtures; keine Schemakopie oder automatische Migration im Abstimmungsauftrag.

## CM-004

**Web-Qualitätsgates und echte Testzählung ergänzen** — P1; Status: **In Progress**; Komponente: Web/CI/QA; Phase: [CM-1](ROADMAP.md#cm-1).

- Beschreibung: Node-Lockfile-Install, Typecheck, Lint, Tests und Build in CI prüfen. Plattformabhängige Parserprüfung wirklich unter Windows ausführen oder explizit als nicht ausgeführt kennzeichnen.
- Technische Evidenz: AF-004: nur Windows-Workflow; Vitest-Parserfall beendet unter Linux ohne Assertion und wird trotzdem als passed gezählt.
- Dateien/Module: package.json; .github/workflows/; tests/configuration.test.ts
- Abhängigkeiten/Freigaben: Keine Produktänderung; Testtoolversionen aus Lockfile.
- Akzeptanzkriterien: Alle Webgates auf PR prüfbar; keine stille Nullassertion als Windows-Nachweis; PR-Fehler führt ungleich null.
- Verifikation: Absichtlich gebrochene Typ-/Test-/Parserfixtures im geeigneten Testzweig; tatsächliche Testzahl und Plattform im Ergebnis.

A/B-Fortschritt: Linux-/Windows-Webgates und tatsächlicher Windows-Parser jetzt grün (Lauf 43454638089), stille Linux-Frühreturns entfernt. Die ursprünglich weiter geforderte gezielte CI-Gate-Fault-Injection ist nicht durchgeführt; deshalb diese ältere Aufgabe nicht Done. CM-017..022 besitzen ihre eigenen erfüllten A/B-Kriterien.

## CM-005

**Vollständige Windows-Server-2022-Abnahme belegen** — P1; Status: **Blocked**; Komponente: Windows/QA; Phase: [CM-2](ROADMAP.md#cm-2).

- Beschreibung: Eine vollständig aktualisierte isolierte Ziel-VM ohne globales .NET mit dem Produktionsartefakt prüfen; reales Installieren braucht eigene Freigabe.
- Technische Evidenz: AF-005: CI-Self-Tests und historische Bedienberichte ersetzen keine vollständige versionierte Abnahmematrix.
- Dateien/Module: docs/windows-setup-0.3.0-retest.md; Windows Self-Tests; tests/; externes Testharness-Vertragsangebot
- Abhängigkeiten/Freigaben: Eigentümerfreigabe für echte Drittanbieterinstallationen; Infrastruktur-Owner stellt isolierte VM/Reset bereit; CM-001 für öffentliche Distribution.
- Akzeptanzkriterien: OS/UBR, Artefakt-SHA, Single-File-Start, echte DPI, Pflichtpakete, Rechte, Nachprüfung, Wiederholung, Abbruch/Neustartfälle dokumentiert.
- Verifikation: Frischer Snapshot je Szenario, tatsächliche Binärversion/Architektur, Vorher-/Nachherzustand, maschinenlesbare Berichte und sichere Artefaktablage; keine Produktionsgeräte.

## CM-006

**Dateihandoff und lokale Angreifergrenze härten** — P1; Status: **In Progress**; Komponente: Windows/Supply Chain; Phase: [CM-1](ROADMAP.md#cm-1).

- Beschreibung: Mock-Befund zwischen Prüfung und Prozessstart prüfen, Rechte-/ACL-/Reparse-/Cross-Process-Modell festlegen und kleinste sichere Handoff-Strategie testen.
- Technische Evidenz: AF-006 Probable: Fixture kann nach verification-completed vor ProcessRunner geändert werden; privilegierter Windows-Exploit nicht getestet.
- Dateien/Module: modules/Installation.psm1; Downloads.psm1; EngineBundle.cs; PowerShellWorkerClient.cs; Tests
- Abhängigkeiten/Freigaben: Synthetische Tests zunächst ausreichend; reale Exploit-/Admin-Tests nur gesondert und isoliert.
- Akzeptanzkriterien: Keine ausführbare geänderte Fixture nach erfolgreich behaupteter Prüfung; Pfadaustausch, parallele Instanzen und Rechte getrennt testen; bestehende Installer weiterhin verwendbar.
- Verifikation: Deterministische Mutations-/Reparse-/Paralleltests ohne Installerprozesse; zusätzliche Windows-Dateisystemtests mit dokumentierten Privilegien.

## CM-007

**Session-Widerruf und Allowlist-Lebenszyklus entscheiden** — P2; Status: **Ready**; Komponente: Web/Auth; Phase: [CM-1](ROADMAP.md#cm-1).

- Beschreibung: Erwartete Semantik bei Benutzerentfernung, Rollenwechsel, Logout und Schlüsselrotation festlegen; kleinste Lösung ohne vorschnelle zentrale Datenbank wählen.
- Technische Evidenz: AF-007: isAllowedUser=false bei weiterhin gültigem signiertem Cookie; acht Stunden stateless Sessions.
- Dateien/Module: src/lib/auth.ts; Auth-Routen; tests/auth.test.ts; docs/security.md
- Abhängigkeiten/Freigaben: Lokale Auth-Entscheidung; plattformweites SSO wäre gesonderter Vertrag.
- Akzeptanzkriterien: Dokumentierter Widerrufs-/Ablaufvertrag und passende Tests; keine behauptete zentrale Revocation, solange nicht implementiert.
- Verifikation: Entfernte Benutzer, Rollenwechsel, Ablauf, Logout, Secretrotation und direkte APIs mit synthetischen Tokens.

## CM-008

**Web-Fehlerfälle und OAuth-Byteprüfung korrigieren** — P2; Status: **Ready**; Komponente: Web/Auth/UI; Phase: [CM-1](ROADMAP.md#cm-1).

- Beschreibung: Byte-Längen vor timingSafeEqual prüfen und nicht-JSON/leere Upstreamfehler benutzerverständlich behandeln; keine Statusfehler als Download-Erfolg ausgeben.
- Technische Evidenz: AF-008: Unicode-State produziert 500; AF-011: leere 500-Antwort zeigt rohen JSON-Parserfehler im Browser.
- Dateien/Module: src/app/api/auth/github/callback/route.ts; src/components/setup-wizard.tsx; API-/Browser-Tests
- Abhängigkeiten/Freigaben: Keine echten OAuth-Credentials nötig; echte Login-Abnahme separat.
- Akzeptanzkriterien: Ungültiger State fail-closed ohne 500; HTML/leere Fehlerantworten verständlich; erfolgreiche ZIPs unverändert.
- Verifikation: UTF-8 vs. UTF-16-Längen, fehlender State/Cookie, leere/HTML/JSON-Fehler und gültiger ZIP-Download mit Mocks.

## CM-009

**Trust- und Installermodus in der UI korrekt benennen** — P1; Status: **Ready**; Komponente: Web/UI/Sicherheitskommunikation; Phase: [CM-1](ROADMAP.md#cm-1).

- Beschreibung: Wizardtexte mit den tatsächlichen Engine-Definitionen abgleichen; keine zweite konkurrierende Trust-Quelle einführen.
- Technische Evidenz: AF-009: Browser zeigt Python install manager und official signed 7-Zip installer, obwohl klassische EXE und hashgebundene unsigned MSI verwendet werden.
- Dateien/Module: src/components/setup-wizard.tsx; katalognahe Metadaten; Browser-Tests
- Abhängigkeiten/Freigaben: Installer-Trust unverändert; CM-010 kann Nachvollziehbarkeit ergänzen.
- Akzeptanzkriterien: Keine pauschale Signaturzusage für unsigned Ausnahmen; Python-/manuelle/unsupported-Pfade stimmen; keine Änderung an Prüfroutinen.
- Verifikation: Gerenderte Paketbeschreibungen gegen genehmigte Modi; Negativprüfung auf irreführende Signatur-/Automatikzusagen.

## CM-010

**Aufgelöste Installer- und Build-Provenienz erfassen** — P1; Status: **In Progress**; Komponente: Windows/Reporting/Release; Phase: [CM-2](ROADMAP.md#cm-2).

- Beschreibung: Quellrevision, tatsächliche Download-/Final-URI, erwartete/ist Digests, Signer und exakte Toolchain/Versionen reproduzierbar berichten, ohne Query-Secrets zu protokollieren.
- Technische Evidenz: AF-010: Paketbericht hat Source/Version/Status, aber keinen vollständigen Binary-Digest-/Signerbeleg; dynamische Feeds und Versionsbereiche verhindern Gleichsetzung von Code-SHA und Installerbytes.
- Dateien/Module: Logging.psm1; GuiWorker.psm1; SetupRunReport.cs; Packaging; CI; Toolchainpins
- Abhängigkeiten/Freigaben: Datenschutz-/Redaktionsregeln; mit CM-001 koordinieren, keine neue externe Control Plane.
- Akzeptanzkriterien: Bericht kann einen Installationsversuch eindeutigen Bytes/Toolchain zuordnen; Fehlerpfade erhalten; Hash wird nicht als Herausgebersignatur bezeichnet.
- Verifikation: Vorhersehbare Mockmetadaten, Redirect-/Digestwechsel, Queryredaktion, Offlinebezug und Toolchain-Reproduktion.

## CM-011

**Versionierten Profiladapter implementieren** — P2; Status: **Blocked**; Komponente: Profilverarbeitung; Phase: [CM-3](ROADMAP.md#cm-3).

- Beschreibung: Erst nach CM-003 einen begrenzten Adapter zwischen getrennten Quell-/Konsumentenmodellen implementieren; Legacy-Profile bleiben lesbar.
- Technische Evidenz: AF-003 und Proposed-Vertrag: Targetplattform/Workflow und ID-Kollisionen sind kein reines Feldumbenennen.
- Dateien/Module: src/lib/profiles.ts; künftige Adaptertests; schemas/; Proposed-Vertrag
- Abhängigkeiten/Freigaben: CM-003 explizit akzeptiert, Produzentenversion/Mapping abgestimmt; eigener Implementierungsauftrag.
- Akzeptanzkriterien: Atomare Validierung, versioniertes Mapping, klare Fehler, keine Befehle/URLs aus Daten; lokale Nutzung unabhängig.
- Verifikation: Alle realen Profile beider Snapshots plus unbekannte Versionen/IDs, Konflikte, Limits, Linux/macOS und unzulässige Felder.

## CM-012

**Read-only GitHub-Provider erst nach Vertrag bauen** — P2; Status: **Blocked**; Komponente: ConfigurationProvider; Phase: [CM-3](ROADMAP.md#cm-3).

- Beschreibung: Optionalen snapshotgebundenen Reader mit minimalen Rechten, lokalen Testfixtures und Offline-/Cache-Semantik ergänzen; kein Editor oder Write-Token als Voraussetzung.
- Technische Evidenz: AF-003: nur LocalConfigurationProvider implementiert; OAuth-Login liefert keine Repo-Contents-Integration.
- Dateien/Module: src/lib/profiles.ts; künftige Provider-/Contract-Tests; Deployment-Dokumentation
- Abhängigkeiten/Freigaben: CM-011 und CM-003; ausdrücklich freigegebene Credential-/Netzanforderungen und Fehlerpolitik.
- Akzeptanzkriterien: Unveränderlicher SHA, erlaubte Quellpfade, Gesamtvalidierung, last-known-good nur markiert nach Policy; keine Tokens an Browser/Gerät.
- Verifikation: 401/403/404/Rate-Limit, Timeout, Teilbestand, falscher Digest, Branchbewegung, Offline und Cache-Alter; keine echten Secrets in Tests.

## CM-013

**Eigenständigen Betriebs-/Integrationsvertrag vorbereiten** — P2; Status: **Blocked**; Komponente: Betrieb/Architektur; Phase: [CM-4](ROADMAP.md#cm-4).

- Beschreibung: Nur bei beauftragtem Bedarf einen Workload-/Proxy-/Health-/Auth-Vertrag anbieten; keine Infra-Dateien aus Nachbar-Repos kopieren oder Dienste deployen.
- Technische Evidenz: REPO.md: aktueller Standalone-Portalpfad; keine tatsächliche Hub-/Home-/Cloud-Kopplung nachgewiesen.
- Dateien/Module: REPO.md; docs/deployment.md; künftige versionierte Schnittstellenbeschreibung
- Abhängigkeiten/Freigaben: Konkreter Betriebsauftrag und zuständige Centrality-/Home-/Cloud-/Hub-Entscheidungen; CM-002 vor Docker-Nachweis.
- Akzeptanzkriterien: Owner, Versionen, Listener, Secretschnittstelle, AuthN/AuthZ, Readiness, Fehler, Daten-/Restoregrenzen und Rollback klar; App bleibt unabhängig.
- Verifikation: Isolierte positive/negative Proxy-/API-/Readiness-Prüfungen, keine öffentlichen oder produktiven Änderungen ohne Freigabe.

## CM-014

**Späteren Gerätezugangsvertrag nur als Vorschlag vorbereiten** — P3; Status: **Blocked**; Komponente: Zukunftsintegration; Phase: [CM-5](ROADMAP.md#cm-5).

- Beschreibung: Keine VPN-Funktion implementieren. Erst bei separatem Auftrag Verantwortungen und Sicherheitsvertrag für Enrollment/Ablauf/Widerruf erarbeiten.
- Technische Evidenz: Centrality D-006 und globale Phase 7; aktuelle App besitzt keine passende Control Plane oder Geräteidentität.
- Dateien/Module: Künftiger Proposed-Vertrag; Verweise auf Centrality
- Abhängigkeiten/Freigaben: Globale Sicherheits-/Betriebsgates und Eigentümerfreigabe; CM-001/CM-005/CM-013; kein Tailscale-MVP-Automatismus.
- Akzeptanzkriterien: Scope, MFA/AuthZ, Geräteschlüssel, APIs/Versionen, TTL, aktiver Widerruf, minimale Rechte und Auditereignisse vollständig beschrieben.
- Verifikation: Vertraglich festgelegte Positiv-/Negativfälle für Ablauf, Offline/Crash, Widerruf und Offboarding; keine Implementierung in diesem Task.

## CM-015

**Engineering-Baseline und Initialaudit reviewfähig erstellen** — P1; Status: **Done**; Komponente: Dokumentation/Audit; Phase: [CM-0](ROADMAP.md#cm-0).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-015). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-016

**Engine-Cache-Publikation nebenläufigkeitssicher machen** — P1; Status: **Done** (PR #8 gemergt, in main 5f878a7 geprüft); Komponente: Embedded Engine/GUI-Tests; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-016). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-017

**Public-first-Produktvertrag und Architektur dokumentieren** — P1; Status: **Done**; Komponente: Architektur/Dokumentation; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-017). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-018

**Öffentlicher Windows-Konfigurator und Katalog** — P1; Status: **Done**; Komponente: Web/UI; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-018). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-019

**Deterministische Mehrprofil-/Abhängigkeitsauflösung** — P1; Status: **Done**; Komponente: Reiner Planer; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-019). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-020

**Sitzungsspeicherung und explizite Overrides** — P1; Status: **Done**; Komponente: Browserzustand; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-020). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-021

**Begrenzte anonyme serverseitige Planvalidierung** — P1; Status: **Done**; Komponente: Öffentliche API/Sicherheit; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-021). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-022

**Isolierte Preview und Web-/Browser-CI** — P1; Status: **Done**; Komponente: Entwicklung/QA; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-022). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-023

**Snapshotvertrag akzeptieren und offline importieren** — P1; Status: **Blocked**; Komponente: Cross-Repo-Datenvertrag; Phase: [CM-3](ROADMAP.md#cm-3).

- Beschreibung: Proposed public-snapshot-v1-Vertrag mit Owner reviewen; erst nach Annahme Adapter/Offlineimport implementieren.
- Technische Evidenz: F-07/AF-003 weiterhin bestätigt; PD-002 benennt Quelle, ersetzt kein konkretes Schema-Review.
- Dateien/Module: docs/integrations/public-snapshot-v1-proposal.md; späterer Importer; CM-003/011
- Abhängigkeiten/Freigaben: Explizite Vertrags-/öffentliche Dateisatzfreigabe und separater C-Auftrag; keine fremden Schreibzugriffe.
- Akzeptanzkriterien: Volle SHA-/Schema-/Digestbindung, alle Referenzen/IDs/Targets, atomare Aktivierung, keine privaten Geräte/Secrets; reproduzierbarer Offlinebestand.
- Verifikation: Commitgebundene Producer-/Consumerfixtures, falsche Versionen/Hashes/Referenzen, unbekannte Aktionen und bytegleicher Wiederholungsimport.

## CM-024

**Sichere öffentliche Setup-Downloadintegration** — P1; Status: **Blocked**; Komponente: Distribution/Download-UX; Phase: [CM-2](ROADMAP.md#cm-2).

- Beschreibung: JSON-Preview und separat autorisierter lokaler JSON-Import/Dry-Run (CM-028..031); öffentliche ausführbare ZIP-/EXE-Distribution erst nach Releasefreigaben.
- Technische Evidenz: PD-001 und unveränderte CM-001/005/006/010; Alternativenvergleich im Produktauftrag.
- Dateien/Module: Öffentliche Download-UX; spätere lokale Adapter; bestehende Bootstrap-/Bundlemodule
- Abhängigkeiten/Freigaben: Unabhängiger Release-Trust, Zielsystemnachweise, eigener D-Auftrag; keine Freischaltung per bloßem UI-/Envflag.
- Akzeptanzkriterien: Keine öffentliche ausführbare Ausgabe bis Freigabe; danach passende signierte/validierte lokale Übergabe ohne Portal-/Agentenzwang.
- Verifikation: Negativtests gegen anonymen ZIP-/EXE-Zugriff; lokale Plan-/OS-/x64-/Signer-/Hash-/Bestätigungsprüfung mit Fixtures vor echten separat genehmigten Tests.

## CM-025

**Windows-Matrix und lokale Planübergabe nachweisen** — P1; Status: **Blocked**; Komponente: Windows-Kompatibilität; Phase: [CM-2](ROADMAP.md#cm-2).

- Beschreibung: Matrix zwischen Planbarkeit, vorhandenen Strategien und echter Installation pflegen; spätere native Planübergabe testen.
- Technische Evidenz: docs/windows-platform-matrix.md trennt WinGet Windows11 und Servermodi; keine aktuelle reale Win11-Installerabnahme.
- Dateien/Module: Kompatibilitätsmatrix; spätere Bootstrap-/GUI-Planadaptertests; Retestdokumentation
- Abhängigkeiten/Freigaben: CM-024-Gates und eigene Autorisierung isolierter echter Tests; PR #8 ist gemergt, lokaler JSON-Import/Dry-Run separat über CM-028..031 autorisiert.
- Akzeptanzkriterien: x64-Ziele, keine Core-/ARM-Zusagen; Previewformat nicht direkt ausführbar; tatsächliche Version/Architektur, Rechte, Offline/Neustart/Idempotenz nachgewiesen.
- Verifikation: Matrixreview jetzt; später freigegebene frische VMs mit Quell-/Artefakt-/Plan-/OSbindung und negativen Ziel-/Rechtefällen.

## CM-026

**UX-Runde 1: Auswahl, Targetfilter und Layout konsistent machen** — P1; Status: **Done**; Komponente: öffentlicher Konfigurator/QA; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-026). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-027

**ZIP-Determinismus und CI-Baseline** — P0; Status: **Done**; Komponente: ZIP/CI; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-027). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-028

**Gemeinsamen lokalen Setup-Plan-Vertrag v1 implementieren** — P1; Status: **Done**; Komponente: TS/.NET/Schema; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-028). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-029

**Servervalidierten Setup-JSON-Export anbinden** — P1; Status: **Done**; Komponente: Web/API/UI; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-029). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-030

**Nativen Snapshotimport und sicheren Dry-Run ergänzen** — P1; Status: **Done**; Komponente: WinForms/Dateisicherheit/Worker; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-030). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-031

**Gemeinsame Contractfixtures und Integrationsnachweise** — P1; Status: **Done**; Komponente: QA/Dokumentation; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-031). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-032

**Windows-v1-Baseline nach PR #12 synchronisieren** — P1; Status: **Done**; Komponente: Dokumentation/Audit; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-032). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-033

**Importierten Ausführungsvertrag ohne Aktivierung vorbereiten** — P1; Status: **Done**; Komponente: Nativer Reviewzustand/Sicherheitsvertrag; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-033). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-034

**Windows-11-Previewadapter ohne Registrierung vorbereiten** — P1; Status: **Done**; Komponente: Native Plattformvorbereitung; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-034). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-035

**Öffentliche Snapshot-Vertragsgrenzen synthetisch absichern** — P1; Status: **Done**; Komponente: Consumer-Contracttests/Datenentscheidung; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-035). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-036

**Verifizierte Installerdatei bis zum Prozessende sperren** — P1; Status: **Done**; Komponente: Installer-Handoff/Sicherheit; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-036). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-037

**Geprüfte Installerbytes und Quellen im Bericht erhalten** — P1; Status: **Done**; Komponente: Installer-/Worker-/Report-Provenienz; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-037). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-038

**Release-Vertrauensplan und ausführbare Zielsystemmatrix vorbereiten** — P1; Status: **Done**; Komponente: Release/QA-Vorbereitung; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-038). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-039

**Legacy-Downloadfehler und Installermodus verständlich anzeigen** — P1; Status: **Done**; Komponente: Geschütztes Wizard-UX; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-039). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-040

**OAuth-Statevergleich gegen UTF8-Längenfehler härten** — P1; Status: **Done**; Komponente: Bestehender OAuth-Callback; Phase: [CM-1](ROADMAP.md#cm-1).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-040). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-041

**Fehlende Docker-Checkoutdateien bereitstellen** — P1; Status: **In Progress**; Komponente: Entwicklungs-/Containerbuild-Voraussetzungen; Phase: [CM-1](ROADMAP.md#cm-1).

- Beschreibung: Tatsächlich referenzierten public-Ordner und sichere wertfreie Env-Vorlage versionieren; keine Container starten oder Authvorgaben lockern.
- Technische Evidenz: Dockerfile COPY /app/public sowie dokumentiertes .env.example fehlten; Dockerinfo scheitert hier an Socketberechtigung.
- Dateien/Module: public/.gitkeep; .env.example; .gitignore; Deploymentdokumentation.
- Abhängigkeiten/Freigaben: Dockerdaemonzugriff und isolierter Clean-Checkout-Build/Health/API-Test fehlen; keine Gruppenzuordnung/Sudo-/Hoständerung als Umgehung.
- Akzeptanzkriterien: Alle COPY-Quellen vorhanden; einzig explizite Env-Beispieldatei aus Ignore ausnehmen, echte Dateien weiter ignoriert; leere Authwerte; vollständigen Dockerbuild erst nach tatsächlichem Test als bestanden melden.
- Verifikation: Git-/Datei-/Env-Struktur geprüft; vollständige Web-CI 43566003380 für 73db0ef erfolgreich; Dockerbuild/-start ausdrücklich nicht durchgeführt, CM-002/041 bleiben offen.

## CM-042

**Linux-/Ubuntu-Provisionierung über lokalen Runner** — P1; Status: **Done** (2026-11-15: Apply auf `huu-server-01` erfolgreich, zweiter Dry-Run `no-changes`, Eigentümerlauf; Beleg [Prüfprotokoll](docs/audits/linux-runner.md)); Komponente: neuer Linux-Plan, Linux-Katalog, lokaler Runner; Phase: CM-6 (neu, siehe Centrality).

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-042). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-043

**Linux-Runner/Plan als geprüftes Bundle aus lokalem Portal** — P1; Status: **Done** (PR #28, `fb258aa`; Bundle per `scp` auf `huu-server-01` übertragen und ausgeführt), **keine** Freigabe für reale Installation oder öffentliche Distribution; Phase: CM-6.

[Historische Aufgabenbeschreibung, Akzeptanzkriterien und Nachweise](https://github.com/muk4li/configureMe/blob/44c795df99a643acd406c04b2e46817e5baabcd9/TASKS.md#cm-043). Done bezeichnet den dokumentierten Aufgabenumfang, keine darüber hinausgehende Release-/Installations-/Betriebsfreigabe.

## CM-045

**Apply-Bericht ohne ausgeführte Aktionen** — P3; Status: **Backlog**.

- Befund 2026-11-15 (Lauf auf `huu-server-01`): Im Apply-Bericht ist `actions` auch bei `succeeded` leer; der Dry-Run zeigt die geplanten Befehle. Apply-Bericht soll die tatsächlich ausgeführten Aktionen enthalten. Kein Sicherheitsproblem, nur Nachvollziehbarkeit.

## CM-044

**Portalzugang aus Ubuntu-VM über kontrollierten LAN-Pfad** — P1; Status: **Blocked bis HL-011/015/016 und VM-Netz HL-012/013 geklärt**, Phase: CM-6.

- Auftrag: sicheren Transport der Weboberfläche und CM-043-Downloads vom Windows-Host zur VM definieren, einschließlich Host-Bindung, TLS/Artefaktherkunft, erlaubten Clients/Origins, Auth und Limits. **Keine Remote Execution, kein SSH-/Docker-/Hyper-V-Zugriff durch das Portal und keine Router-Portfreigabe.**
- Abhängigkeiten: HL-011/015/016 sowie HL-012/013, gemeinsame Regeln mit HL-018. Host-Firewallkonfiguration ist myHome-Lab-Verantwortung; configureMe dokumentiert App-Bindung und sicherheitsrelevante Endpunkte.
- Akzeptanz: nach expliziter Host-Freigabe erlaubter VM-Zugriff; unerlaubte LAN-, externe und Admin-/Downloadzugriffe negativ getestet. Kein `0.0.0.0`-/Origin-Bypass als pauschale Lösung; ohne vertrauenswürdigen LAN-Transport nur unabhängig verifiziertes Offline-Handoff.
- Tests: synthetische Origin-/ACL-/Downloadfälle, danach reale LAN-Positiv-/Negativtests in gemeinsamer Session.
- Vertrag: [Lokaler Portal-Handoff](docs/huu-local-portal-handoff.md).

## Priorisierte nächste Arbeit

1. **CM-001 / P0:** unabhängige Release-Vertrauensentscheidung und Distributionsgate vorbereiten; keine Signer-Credentials anfassen.
2. **CM-006 / P1:** lokale Handoff-Angriffsannahme mit Windows-Dateisystemtests eingrenzen und absichern.
3. **CM-002 / P1:** Clean-Checkout-Docker-/Env-Voraussetzungen reparieren.
4. **CM-004 / P1:** Webgates und echte plattformabhängige Testzählung ergänzen.
5. **CM-003 / P1:** Proposed-Datenvertrag mit Datenowner reviewen; noch keinen GitHub-Provider bauen.

Public-first A/B (CM-017..022) ist durch PD-001..004 zusätzlich autorisiert. Externer Datenimport/ausführbare Distribution/echte Zielsystemabnahme (CM-023/024/025) bleiben gesperrt; der Masterauftrag autorisiert separat CM-027..031 für JSON-Import/Dry-Run. CM-016 ist durch den gemergten separaten PR #8 abgeschlossen. Die obige Sicherheitspriorisierung bleibt bestehen; eine reine Vorschau benötigt keine ausführbare Releasefreigabe.

CM-009 ist ein kleiner parallel ausführbarer lokaler Korrektur-PR; CM-005 bleibt bis zur Freigabe realer VM-Installationen blockiert. Eine Dokumentationsbaseline macht keine dieser Produktaufgaben automatisch Done.

CM-012-Präzisierung durch PD-002: kein GitHub-Runtimeprovider für die öffentliche Seite. Ein künftiger Reader wäre höchstens ein separat autorisierter manueller Snapshotimport; CM-003/011/023 müssen zuerst erfüllt sein.

A/B-Abschlussnachweis: [Web-CI 43454638089](https://github.com/muk4li/configureMe/actions/runs/43454638089) für c5bcdba, beide Plattformjobs erfolgreich; lokal 39 Unit-/API-Tests plus 1 expliziter Linux-Skip, 12 Browserfälle, Preview-Smoke und Scopeprüfung. CM-017..022 Done bedeutet keine C/D-, Release-, Deployment- oder globale Architekturfreigabe.

## CM-FB1 – Feedback in menschenbedienten Web-UIs (nur Backlog)

- **Status:** Backlog; keine UI-/Installer-/API-Änderung. Gilt nur für das menschenbediente Webportal, **nicht** für Setup-Bundles, CLIs oder den Windows/Linux-Runner.
- Grundlage: [Centrality ADR-011](https://github.com/muk4li/centrality/blob/main/docs/decisions/ADR-011-ECOSYSTEM-FEEDBACK.md), [feetbackhurts v1](https://github.com/muk4li/feetbackhurts/blob/main/docs/CONTRACT.md); feste `appId=configure-me`.
- Der spätere kleine Link „Feedback geben“ und Fehler-/Ideen-Dialog dürfen **keine** Geräteinformationen, geplante Aktionen, Profile, Installationsdaten, Geheimnisse, Tokens oder Querystrings automatisch versenden.
- **Abhängigkeit:** öffentlicher feetbackhurts-POST-Ingest mit Security-, Datenschutz- und Restore-Freigabe (FH-003), danach eigener PR mit lokalem End-to-End-Test. Kein GitHub-Token im Browser.

## CM-046

In Progress. [Manjaro preview](docs/manjaro-preview.md): public selection, strict non-executable export, local read-only check, unit/browser tests. Done only after relevant CI and review; no physical acceptance claimed.

## CM-047

In Progress. Local Pacman dry-run and interactive apply candidate implemented with mock tests; no target acceptance. Node/npm isolated manager candidate and signed bundle workflow implemented; VS Code if missing remains manual. Manjaro target-branch/package-source verification, explicit local dry-run/apply, no partial upgrades, idempotent verification. Python/pip, parallel Node 24/26 + npm (user-level manager), Tailscale client, existing VS Code detection, standard tools. No AUR or service activation by default. Separate local install authorization and public release gate CM-001/024.

## CM-048

In Progress. [Pilot deployment contract](docs/manjaro-pilot.md), isolated Compose smoke and signed-fixture workflow; public planning without login under configureme.htbui.de; CM-002/041 and CM-013, HTTPS, proxy limits, anonymous/private isolation, health, deployment review in myCloud-Lab. Executable distribution stays gated.

## CM-049

Backlog. Proposed OIDC migration per Centrality ADR-007/008; use issuer+sub, server-side authorization, no tokens in browser storage, user isolation tests; public planner remains usable during identity outages.

## CM-050

Backlog. Multiple personal profiles, settings, per-device reports and history; authenticated user-scoped persistence, export/delete, backup and restore, explicit upload and redaction. CM-003/023 remain the separate Git snapshot contract; no real inventories in public Git.

## CM-051

Blocked. Proposed trusted features for authenticated and explicitly authorized users over a separately verified Tailscale path, not browser claims or forwarded-header trust. Private sources and controlled provisioning require CM-014, accepted Centrality boundary and negative authorization tests. No automatic VPN enrollment or remote execution.
