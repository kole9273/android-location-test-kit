# Kit de test de localisation Android

[English](README.md) · [Español](README.es.md) · [日本語](README.ja.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Bahasa Indonesia](README.id.md)

Rejouez le même parcours GPX de 26 secondes pour vérifier comment une application Android réagit à un déplacement, à un arrêt et à la dernière position du parcours.

**[Installer GPS Emulator sur Google Play](https://play.google.com/store/apps/details?id=dev.gpsemulator.app&hl=fr&utm_source=github&utm_medium=referral&utm_campaign=android_location_test_kit_fr&referrer=utm_source%3Dgithub%26utm_medium%3Dreferral%26utm_campaign%3Dandroid_location_test_kit_fr)** sur un téléphone de test équipé d’Android 8.0 ou d’une version ultérieure. L’application est gratuite et contient des annonces.

[Guide rapide avec le trajet GPX sur le site officiel](https://kapapps.com/gps-emulator/fr/).

1. Téléchargez le [parcours d’exercice](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/gps-practice-route.gpx) et le [CSV des positions attendues](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/expected-fixes.csv). Le parcours utilise des coordonnées fictives.
2. Dans les options pour les développeurs du téléphone, sélectionnez GPS Emulator comme application de position fictive. Activez la journalisation des positions dans l’application que vous testez.
3. Dans le menu de la carte de GPS Emulator, ouvrez la lecture d’un parcours GPX. Sélectionnez le fichier d’exercice et choisissez la lecture selon les horodatages du fichier. Prenez la première position reçue comme point de départ du chronomètre.
4. Vérifiez que les coordonnées restent fixes entre la 8e et la 18e seconde et que la position finale est atteinte à la 26e seconde. Arrêtez ensuite la lecture dans GPS Emulator.

| Temps écoulé | Latitude | Longitude |
| ---: | ---: | ---: |
| 0 s | 0.120000 | 0.340000 |
| 8 s | 0.120000 | 0.340100 |
| 18 s | 0.120000 | 0.340100 |
| 26 s | 0.120000 | 0.340200 |

[Télécharger les trois parcours et l’outil de vérification hors ligne (ZIP)](https://github.com/kole9273/android-location-test-kit/releases/download/v1.3.0/android-location-test-kit-1.3.0.zip). Le [guide détaillé en anglais](README.md) explique comment vérifier les positions manquantes et les événements de franchissement de zone.
