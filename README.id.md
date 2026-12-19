# Kit pengujian lokasi Android

[English](README.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [日本語](README.ja.md)

Putar ulang rute GPX berdurasi 26 detik untuk memeriksa respons aplikasi Android saat perangkat bergerak, berhenti, dan tiba di posisi akhir.

**[Instal GPS Emulator dari Google Play](https://play.google.com/store/apps/details?id=dev.gpsemulator.app&hl=id&gl=ID&utm_source=github&utm_medium=referral&utm_campaign=android_location_test_kit_id&referrer=utm_source%3Dgithub%26utm_medium%3Dreferral%26utm_campaign%3Dandroid_location_test_kit_id)** di ponsel uji dengan Android 8.0 atau yang lebih baru. Aplikasi ini gratis dan menampilkan iklan.

1. Unduh [rute latihan](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/gps-practice-route.gpx) dan [CSV berisi posisi yang diharapkan](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/expected-fixes.csv). Rute menggunakan koordinat fiktif.
2. Di Opsi developer pada ponsel uji, pilih GPS Emulator sebagai aplikasi lokasi tiruan. Aktifkan pencatatan lokasi di aplikasi yang sedang diuji.
3. Buka pemutaran rute GPX dari menu peta di GPS Emulator. Pilih berkas latihan dan putar berdasarkan waktu yang tercatat di berkas. Jadikan posisi pertama yang diterima sebagai detik ke-0.
4. Pastikan koordinat tetap sama dari detik ke-8 hingga detik ke-18 dan posisi akhir diterima pada detik ke-26. Setelah selesai, hentikan pemutaran di GPS Emulator.

| Waktu berlalu | Lintang | Bujur |
| ---: | ---: | ---: |
| 0 dtk | 0.120000 | 0.340000 |
| 8 dtk | 0.120000 | 0.340100 |
| 18 dtk | 0.120000 | 0.340100 |
| 26 dtk | 0.120000 | 0.340200 |

[Unduh ketiga rute dan alat pemeriksa luring (ZIP)](https://github.com/kole9273/android-location-test-kit/releases/download/v1.3.0/android-location-test-kit-1.3.0.zip). [Panduan lengkap berbahasa Inggris](README.md) menjelaskan cara mendeteksi posisi yang tidak tercatat dan memeriksa peristiwa saat perangkat masuk atau keluar dari area geofence.
