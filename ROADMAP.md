# Lokale technische Roadmap

Stand: 2026-11-13. Diese Roadmap betrifft ausschließlich configureMe; [Centrality](https://github.com/muk4li/centrality) besitzt globale Prioritäten und Abhängigkeiten. Kein lokaler Phasenabschluss bedeutet eine globale Betriebsfreigabe. **Keine Termine zugesagt, keine Zukunftsintegration als vorhanden markiert.** Evidenz: [Initialaudit](docs/audits/initial-audit.md), Aufgaben: [TASKS.md](TASKS.md).


## Public-first-Priorität seit PD-001..004

Lokale Phasen behalten ihre IDs. Innerhalb dieser Phasen gilt: (1) CI-/Engine-Stabilität (separater PR #8 inzwischen gemergt), (2) öffentliche UI, (3) Mehrprofile/Sitzungsänderungen, (4) akzeptierter Snapshotvertrag vor Import, (5) Download-UX mit weiterhin gesperrter ausführbarer Distribution, (6) lokale Planübergabe/Dry-Run gemäß Masterauftrag und separat echte Windows-11-/Server-Abnahme, (7) optionale private Profile/Auth, (8) spätere Centrality-Geräteintegration. A/B dürfen vor Release-Signierung als nicht ausführbare Vorschau entstehen.

CM-1 erhält CM-017..022 (A/B in diesem Feature mit lokalen Tests und Web-CI 43454638089 abgeschlossen): Produktvertrag, öffentliches Routing/Katalog, reine Kombination, Sitzungsspeicherung, begrenzte Serverprüfung und Browser-/CI-Preview. Voraussetzung sind explizite Trustgrenzen und unveränderte private Auth. Abschluss nur mit Unit-/API-/Browsernachweisen und ohne Engine-/Installeraktivität. CM-3 erhält CM-023 erst nach Vertragsannahme. CM-2/4 erhalten CM-024/025: Vergleich/Planexport jetzt, ausführbare ZIPs/reale Installationen und tatsächliche Zielsystemfreigabe erst nach deren Gates; lokaler JSON-Import/Dry-Run ist separat über CM-028..031 autorisiert. Risiken: anonyme Ressourcenlast, irreführende Fixture-/Supportzusagen, manipulierter Browserzustand, voreilige Distribution. Keine globale Phasenfreigabe daraus.

## CM-0

**Audit und Engineering-Baseline.** Status: Abschluss an CM-015 gebunden; offene Produktbefunde sind ausdrücklich zulässig, eine Sicherheitsfreigabe nicht.

- Ziel: aktueller Default-Branch, Architekturautoritäten, Schnittstellen und Prüfgrenzen nachvollziehbar machen.
- Deliverables: AGENTS.md, REPO.md, dieses Dokument, TASKS.md, datierter Audit und Proposed-Datenvertrag.
- Voraussetzungen/Abhängigkeiten: lesbarer Quellstand; Zugriffslücken transparent dokumentiert, keine erfundenen Nachbar-Repo-Entscheidungen.
- Risiken: veraltete Statusangaben, Vermischung privater Daten und öffentlicher Dokumentation, Testzahlen ohne ausgeführte Assertions.
- Akzeptanz: Quellen mit Repo/Pfad/SHA/Datum; Befunde mit Evidenz/Task; Links/IDs/Status geprüft; keine Produkt- oder Nachbar-Codeänderungen.
- Abschlussbeleg: CM-015 vollständig erfüllt und Review-Commit vorhanden; PR nur bei verfügbarem API-Zugriff, sonst Review-Diff und klarer Blocker.

## CM-1

UX-Runde 1 / CM-026: Dependency-Zustände und Targetkatalog konsistent machen, Desktopfläche/Stickyübersicht und Kategoriegrids verbessern, bestehende Planhinweise erklären und lokal lizenzierte Icons ergänzen. Keine neue Engine-/Distributions-/Authfunktion; Abschluss an Unit/API-/Browsernachweise und UI-Review gebunden.

**Stabilität und Codequalität.** Status: geplant, lokale Fehlerarbeit unabhängig von der Plattform möglich.

- Ziel: reproduzierbare Webentwicklung und nachvollziehbare Fehler-/Trust-Aussagen.
- Deliverables: CM-002 Docker-/Env-Basis, CM-004 Web-CI, CM-006 sichere Dateihandoff-Prüfung, CM-008 Web-Fehlerbehandlung, CM-009 konsistente UI-Aussagen; Sessionentscheidung CM-007; CM-016 nebenläufigkeitssichere Engine-Publikation und Testcache-Isolierung.
- Voraussetzungen: CM-0; bestätigte reproduzierbare Fälle und kleinste geeignete Änderung pro PR.
- Risiken: Sicherheitskorrekturen werden durch unpassende Mock-Erleichterungen verdeckt; lokale Fixes brechen Legacy-/native Pakete.
- Abhängigkeiten: keine Hub-/VPN-/Konfigurationsdienst-Pflicht; falls eine Betreiberentscheidung benötigt wird, nur diese Teilaufgabe blockieren.
- Akzeptanz: zielgerichtete Positiv-/Negativtests, Clean-Checkout-Webgates, echte Fehlerzustände bleiben sichtbar; keine Signatur-/Architekturausnahmen ohne konkrete Bindung.
- Abschlussbeleg: alle für den gewählten Umfang verpflichtenden CM-1-Tasks Done, CI-Laufbelege und verbleibende bewusste Risiken mit Eigentümerentscheidung.

## CM-2

**Nachweisbare Windows-Release-Qualität.** Status: geplant; CI-Self-Tests vorhanden, vollständige Zielsystemfreigabe offen.

- Ziel: vertrauenswürdig verteilbares, reproduzierbar nachgeprüftes Windows-Setup.
- Deliverables: CM-001 unabhängige Release-Vertrauenskette/Distributionsgate, CM-005 reale VM-Abnahme, CM-010 aufgelöste Installer-/Toolchain-Provenienz; Handoff-Härtung CM-006.
- Voraussetzungen: stabile CM-1-Basis für betroffene Bereiche, freigegebene isolierte Windows-Testumgebung und explizite Autorisierung echter Installationen.
- Risiken: CET-/Update-/DPI-Varianten, Herstellerrotationen, unsigned Ausnahmen, per-user/systemweite Verwechslung, unvollständige Nachprüfung.
- Abhängigkeiten: externe Signer-/Schlüsselentscheidung; Testinfrastruktur bleibt beim zuständigen Infrastruktur-Owner, Testvertrag/Assertions in configureMe.
- Akzeptanz: Clean VM ohne globales .NET, Produktions-Single-File, Erststart/echte DPI, alle Pflichtpakete, Fehler-/Abbruchfälle und Wiederholung geprüft; unabhängig überprüfbare Herkunft und vollständige Belege.
- Abschlussbeleg: keine unbekannten Pflichtprüfungen; aufgezeichnete Artefakt-/OS-/Versionen und Resultate, tatsächliche Signaturverifikation, menschliches Release-Review. Ein grüner Hosted Runner genügt nicht allein.

## CM-3

**Konfigurationsdaten und Profilverwaltung.** Status: Proposed, Implementierung durch Vertragsfreigabe blockiert.

- Ziel: myConfigs-data sicher nutzen, ohne Daten zu Installer-Code aufzuwerten.
- Deliverables: CM-003 Vertrag/Ownerreview, CM-011 versionierter Adapter mit Migrationstests, anschließend gegebenenfalls CM-012 read-only GitHub-Provider. Ein Schreibeditor ist eine separate spätere Freigabe.
- Voraussetzungen: abgestimmte Schemaidentitäten, Paket-/Workflow-Mapping, unveränderliche Snapshots und Fehlersemantik.
- Risiken: v1-Namenskollisionen, inkompatible IDs, Plattformfilterung mit stillen Paketverlusten, Offline-Stale-Zustände und Credential-Ausweitung.
- Abhängigkeiten: Datenowner-Review in separatem myConfigs-data-Auftrag; Centrality nur bei Änderung übergreifender Grenzen aktualisieren, niemals automatisch.
- Akzeptanz: atomare Gesamtvalidierung, fail-closed Negativfälle, Offline-/Snapshot-/Konflikttests; lokale Entwicklung bleibt ohne Nachbar-Repos möglich.
- Abschlussbeleg: akzeptierter Vertrag plus ausgeführte Produzenten-/Konsumententests und koordinierte Versionen. Der aktuelle Proposed-Text ist kein Implementierungsauftrag.

## CM-4

**Eigenständiger Betrieb und optionale Produktintegration.** Status: geplant/abhängig vom konkreten Bedarf.

- Ziel: klarer Workload-/Proxy-/Auth-Vertrag für Hosting und eventuell Hub-Navigation, keine zentrale Laufzeitabhängigkeit.
- Deliverables: CM-013 versionsgebundene Schnittstellen, Readiness-/Fehlervertrag, direkte API-Negativtests und dokumentierte Betreibergrenzen.
- Voraussetzungen: relevante CM-1/CM-2-Gates, entschiedenes Betriebs-/Expositionsmodell im autoritativen Repo.
- Risiken: VPN mit App-Autorisierung verwechseln, Header-Vertrauen ausweiten, gemeinsame Admin-/Datenbankkopplung einführen.
- Abhängigkeiten: Centrality sowie Home-/Cloud-/Hub-Owner nur für deren tatsächliche Grenze; kein pauschales Gesamtsystem-Monorepo.
- Akzeptanz: configureMe unabhängig start-/testbar; Proxy-/Origin-/Login-/Ausfallverhalten positiv und negativ geprüft, keine ungewollten öffentlichen Routen.
- Abschlussbeleg: expliziter akzeptierter Vertrag und reale Staging-Abnahme; Deployment benötigt einen gesonderten Auftrag.

## CM-5

**Spätere Geräte-Onboarding-Integration.** Status: **Blocked / Zukunft**, keine Implementierungsfreigabe.

- Ziel: nur nach Centrality-Entscheidung minimal berechtigten, zeitlich begrenzten Gerätezugang ermöglichen.
- Deliverables: zunächst ausschließlich CM-014: Proposed-Vertrag mit Ownern, AuthN/AuthZ/MFA, Geräteidentität, APIs/Versionen, Audit, TTL und serverseitigem Widerruf.
- Voraussetzungen: echte Betriebs-/Identity-/VPN-Control-Plane, Release-Trust und vorherige CM-2/CM-4-Nachweise; Freigabe der globalen Abhängigkeiten.
- Risiken: Enrollment-Tokenablauf wird mit Entzug aktiver Netzberechtigung verwechselt; kompromittierte Fremdgeräte und fehlendes Offboarding.
- Abhängigkeiten: globale Centrality-Phase 7 und deren Sicherheitsgates; Tailscale für eigene vertrauenswürdige Geräte autorisiert diese Integration nicht.
- Akzeptanz: anfangs nur vollständiger reviewter Vorschlag; spätere Implementierung erfordert separate Zustimmung sowie Negativtests für Ablauf, Widerruf, Offline/Crash, Schlüssel-/Scope-Trennung und minimale Rechte.
- Abschlussbeleg: lokale Vorbereitung schließt die globale Phase 7 ausdrücklich nicht ab. Keine Control-Plane, Geräteschlüssel oder temporären Netzrechte werden im aktuellen Auftrag implementiert.

## Masterauftrag Setup-Plan v1 (2026-11-14)

Der aktuelle Auftrag autorisiert den lokalen JSON-Vertrag, öffentlichen JSON-Export und sicheren Import/Dry-Run in der bestehenden EXE (CM-027..031), unabhängig von der weiterhin gesperrten ausführbaren Distribution. Keine Auslagerung/zweite Engine. Reihenfolge: ZIP-Ursache/Regression, gemeinsamer Vertrag, Export, Import, Integration/CI. Windows 11 wird modelliert, hat aber noch keinen nativen Adapter. CM-001/005/006/010 und öffentliche Distribution bleiben separate Releasegates; externer Profilimport (CM-023) bleibt Proposed/blockiert. Private Vorlagen und geschützte Provisionierung sind spätere getrennte Bereiche ohne Agenten-/Infrastrukturpflicht für die Grundinstallation.

## Folgeauftrag Windows-v1 nach PR #12

Baseline main f744d63, CM-027..031 implementiert/getestet und gemergt; [erneute Prüfung](docs/audits/windows-v1-baseline.md). Nächster sicherer Schritt ist ein expliziter Ausführungsvertrag mit negativ getesteten Zustandsgrenzen, noch keine Aktivierung importierter Installationen. Windows-11-Adaptervorbereitung nur mit sichtbaren Fähigkeitsgrenzen; Registrierung erst nach echten Plattform-/Detection-/Dry-Run-Nachweisen. Externe Snapshotintegration bleibt Proposed, reale Zielsystemtests und Releases bleiben gesondert freizugeben. Unabhängige Handoff-/Provenienz-/UX-Korrekturen erfolgen separat ohne Systeminstallationen.

CM-033..041 sind in getrennten Reviews umgesetzt beziehungsweise vorbereitet; [Ergebnisse/Gates](docs/audits/windows-v1-progress.md). Die sicheren unabhängigen Teile wurden getestet, importierte Ausführung, echte Windows-11-Registrierung, Datenquellenannahme, Containerabnahme und öffentliche Signer-/Releasefreigabe bleiben getrennt. Kein Reviewstatus ist eine globale Freigabe.

## Public-first multiplatform follow-up (2026-12-11)

Owner direction: public OS-specific standard profiles with browser overrides, fast idempotent local setup; optional authenticated profiles/settings; later additional features gated by authentik and Tailscale. Proposed domain configureme.htbui.de. Start with Manjaro preview and ASUS acceptance device (CM-046/047), preserve Windows/Ubuntu contracts. Hosting readiness CM-048, OIDC CM-049, personal profiles/settings/inventory CM-050 and trusted network CM-051. Actual deployment, release trust, external data contracts and privileged network features retain separate gates.
