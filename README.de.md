# Testkit für Android-Standortdaten

[English](README.md) · [Español](README.es.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [Português (Brasil)](README.pt-BR.md) · [Bahasa Indonesia](README.id.md)

Mit einer 26 Sekunden langen GPX-Route prüfst du, wie eine Android-App auf Bewegung, einen Halt und den letzten Standort einer Route reagiert.

**[GPS Emulator bei Google Play installieren](https://play.google.com/store/apps/details?id=dev.gpsemulator.app&hl=de&gl=DE&utm_source=github&utm_medium=referral&utm_campaign=android_location_test_kit_de&referrer=utm_source%3Dgithub%26utm_medium%3Dreferral%26utm_campaign%3Dandroid_location_test_kit_de)**. Verwende ein Testgerät mit Android 8.0 oder neuer. Die App ist kostenlos und enthält Werbung.

[Kurzanleitung mit GPX-Download auf der Website](https://kapapps.com/gps-emulator/de/).

1. Lade die [Übungsroute](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/gps-practice-route.gpx) und die [CSV mit den erwarteten Standorten](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/expected-fixes.csv) herunter. Die Route verwendet fiktive Koordinaten.
2. Wähle in den Entwickleroptionen des Geräts GPS Emulator als App für simulierte Standorte. Aktiviere die Standortprotokollierung in der App, die du testest.
3. Öffne im Kartenmenü von GPS Emulator die GPX-Wiedergabe, wähle die Übungsdatei und spiele sie anhand ihrer Zeitstempel ab. Die erste empfangene Position zählt als Sekunde 0.
4. Prüfe, ob sich die Koordinaten zwischen Sekunde 8 und Sekunde 18 nicht ändern und ob das Gerät bei Sekunde 26 die Endposition meldet. Beende danach die Wiedergabe in GPS Emulator.

| Vergangene Zeit | Breitengrad | Längengrad |
| ---: | ---: | ---: |
| 0 s | 0.120000 | 0.340000 |
| 8 s | 0.120000 | 0.340100 |
| 18 s | 0.120000 | 0.340100 |
| 26 s | 0.120000 | 0.340200 |

[Alle drei Routen mit Offline-Prüfprogramm herunterladen (ZIP)](https://github.com/kole9273/android-location-test-kit/releases/download/v1.3.0/android-location-test-kit-1.3.0.zip). Die [englische Anleitung](README.md) beschreibt auch Tests auf fehlende Positionen und Geofence-Ereignisse.
