# Track Buddy – Dashboards

Dashboards für die iOS-App Track Buddy. Was hier liegt, erscheint in der App unter
**Dashboards → Weitere Dashboards**, ohne App-Update.

## Dashboard veröffentlichen
1. In der App das Dashboard bauen, dann **Dashboards → … → Teilen** und die Datei sichern.
2. Hier in den Ordner `dashboards/` hochladen (**Add file → Upload files**) und committen.
3. Fertig. GitHub prüft die Datei und baut `catalog.json` neu (rund eine Minute).

Die App sucht beim Öffnen des Dashboards-Tabs höchstens alle 6 Stunden, beim Herunterziehen der Liste sofort
(GitHub liefert eine Änderung bis zu 5 Minuten verzögert aus).

- **Beschreibung (freiwillig):** in der Datei ganz oben `"description": "Kurzer Text",` ergänzen.
- **Ändern:** dasselbe Dashboard in der App anpassen, neu teilen und die alte Datei ersetzen. Wer es schon hat,
  bekommt die neue Fassung angeboten; die eigene Kopie bleibt unverändert.
- **Zurückziehen:** Datei löschen. Bereits hinzugefügte Kopien bleiben bei den Nutzern.
- **Rotes Kreuz am Commit:** Die Datei ist fehlerhaft, der Grund steht unter **Actions**. Die App behält so lange
  den alten Katalog.

`catalog.json` nicht von Hand ändern.
