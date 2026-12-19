# Android の位置情報テストキット

[English](README.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Bahasa Indonesia](README.id.md)

26 秒の GPX ルートを Android で再生し、移動中、停止中、到着時にテスト対象のアプリが受け取る位置情報を確認します。

**[GPS Emulator を Google Play からインストール](https://play.google.com/store/apps/details?id=dev.gpsemulator.app&hl=ja&referrer=utm_source%3Dgithub%26utm_medium%3Dreferral%26utm_campaign%3Dandroid_location_test_kit_ja)**。Android 8.0 以降に対応しています。無料で広告が表示されます。

1. [練習用ルート](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/gps-practice-route.gpx)と[照合用 CSV](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/expected-fixes.csv)をダウンロードします。ルートには架空の座標を使用しています。
2. テスト端末の開発者向けオプションで GPS Emulator を仮の現在地情報アプリに指定し、テスト対象のアプリで位置情報を記録できるようにします。
3. GPS Emulator の地図メニューから GPX ルートの再生を選びます。練習用ファイルを開き、ファイル内の時刻を使って再生します。最初に受信した位置の時刻を 0 秒とします。
4. 8 秒から 18 秒までは座標が変わらず、26 秒で終点に到着することを確認します。テストが終わったら GPS Emulator で再生を停止します。

| 経過時間 | 緯度 | 経度 |
| ---: | ---: | ---: |
| 0 秒 | 0.120000 | 0.340000 |
| 8 秒 | 0.120000 | 0.340100 |
| 18 秒 | 0.120000 | 0.340100 |
| 26 秒 | 0.120000 | 0.340200 |

[3 種類のルートとオフライン照合ツールをダウンロード](https://github.com/kole9273/android-location-test-kit/releases/download/v1.3.0/android-location-test-kit-1.3.0.zip)。位置情報の欠落やジオフェンス通知を確認する方法は、[詳しい手順（英語）](README.md)を参照してください。
