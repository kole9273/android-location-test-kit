# Android location test kit

[Guía en español](README.es.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Bahasa Indonesia](README.id.md)

Run the same 26-second GPX route whenever you need to check how an Android app handles movement, a stationary pause, and the last fix of a route.

**[Install GPS Emulator on Google Play](https://play.google.com/store/apps/details?id=dev.gpsemulator.app&utm_source=github&utm_medium=referral&utm_campaign=android_location_test_kit&referrer=utm_source%3Dgithub%26utm_medium%3Dreferral%26utm_campaign%3Dandroid_location_test_kit)** on an Android 8.0 or newer test phone. GPS Emulator is free and ad-supported.

[Download four routes and the offline checker (ZIP)](https://github.com/kole9273/android-location-test-kit/releases/download/v1.4.0/android-location-test-kit-1.4.0.zip) · Unzip the files and open a GPX route in GPS Emulator. Use the CSV files to check your results.

Choose a route: [26-second practice run](#run-the-practice-route) · [Three geofence crossings](#test-three-geofence-entries-and-exits) · [Three-minute geofence stop](#test-a-geofence-visit-with-a-three-minute-stop) · [Crossing 180° longitude](#check-a-map-crossing-at-180-longitude)

For screenshots, artwork and listing details, see the [GPS Emulator press kit](https://kapapps.com/gps-emulator/press/).

Scan with your Android test phone to open Google Play.

<img src="install.png" width="230" height="230" alt="Install GPS Emulator on Google Play">

## Run the practice route

On a phone, use the [one-tap GPX download](https://kapapps.com/gps-emulator/#timed-gpx-quick-start) in the GPS Emulator guide. For a test run from a computer, use the files below.

1. Download the [GPX practice route](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/gps-practice-route.gpx) and the [expected fixes CSV](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/expected-fixes.csv). Save both files to Downloads if the browser opens their text. The route uses fictional coordinates.
2. On your test phone, enable **Developer options** and choose **GPS Emulator** under **Select mock location app**. Open your app under test and get its location log ready. [Android developer options](https://developer.android.com/studio/debug/dev-options)
3. Open GPS Emulator, choose **Play GPX route** from the map menu, and select the downloaded file. The preview shows four points and **Use the times in the file (26 s)**. Choose **As recorded**, then **Start route**.
4. Compare your app's reported coordinates with the CSV. The first change ends around 8 seconds. The coordinates stay at the same point through second 18, then move again and reach the endpoint at second 26. Tap the **X** stop control in GPS Emulator when you finish.

| Elapsed seconds | Latitude | Longitude | Expected position |
| ---: | ---: | ---: | --- |
| 0 | 0.120000 | 0.340000 | Start |
| 8 | 0.120000 | 0.340100 | Start of the pause |
| 18 | 0.120000 | 0.340100 | End of the pause |
| 26 | 0.120000 | 0.340200 | Endpoint |

Anchor elapsed time to the first fix you observe. Record the device, Android version, provider, and any missing or late fixes so someone else can repeat the test. Check that your app keeps the position steady through the pause and correctly displays the final position.

## Test three geofence entries and exits

[Download GPX](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/three-round-trips.gpx) · [Expected positions every second (CSV)](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/three-round-trips.csv)

Set a circular fence in your test app at latitude **0.0000**, longitude **0.3400**, radius **105 m**. In GPS Emulator, choose **Play GPX route**, open the file and select **As recorded**. Leave **Back and forth** off. The file already includes three round trips.

The route starts 222 m east of the center. Each leg takes 20 seconds, followed by a 10-second stop. With time measured from the start of playback, the first whole-second samples inside are **11, 71 and 131 s**. The first samples back outside are **40, 100 and 160 s**. Stop the simulation at 180 s.

GPS Emulator 1.0.18’s GPX parser and playback engine matched all 181 CSV positions in a local JVM test. The CSV describes geometry. Record Android callbacks separately. [Background delivery can take minutes](https://developer.android.com/develop/sensors-and-location/location/geofencing), so a brief visit can pass between updates. For longer visits, use the [manual round-trip guide](https://kapapps-gps-emulator.web.app/#geofence) at a slower speed.

## Test a geofence visit with a three-minute stop

[Download GPX](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/geofence-dwell.gpx) · [Expected positions every second (CSV)](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/geofence-dwell.csv)

Use the same **105 m** fence centered at latitude **0.0000**, longitude **0.3400**. Replay the file **As recorded** at **1×**. The device starts outside the fence, reaches the center at **30 s**, waits there until **210 s**, and returns to the starting point by **230 s**. Playback ends at **250 s**.

The first whole-second sample inside is **21 s**. The first sample back outside is **220 s**. If you're testing a dwell notification, set a 60-second dwell delay in your app under test and record any callback separately from the location trace. Repeat with the app in the foreground and background and record the device, Android version, and timestamps. The CSV describes the simulated positions. Callback timing varies by device, configuration, and Android background limits. [Android geofencing guidance](https://developer.android.com/develop/sensors-and-location/location/geofencing)

![Expected geofence distance falls below 105 m at 21 seconds, remains at the center from 30 to 210 seconds, and rises above 105 m at 220 seconds.](geofence-dwell-chart.png)

Use the [geofence test log](geofence-test-log.md) to record observed fixes and callback delivery separately.

## Check a map crossing at 180° longitude

Download the [antimeridian GPX](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/antimeridian.gpx) and replay it **As recorded** in GPS Emulator. This fictional track crosses the 180° meridian twice. Zoom in on the first point and watch your app's map, distance counter and heading.

[Expected positions at one-second intervals (CSV)](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/antimeridian-expected.csv)

On a phone, open the [antimeridian exercise](https://kapapps.com/gps-emulator/#gps-test-kit) for one-tap GPX and CSV downloads and the Google Play Install link.

Treat +180° and -180° as the same meridian. Compare elapsed time from the start of playback. Your app may receive fixes at different intervals.

| Elapsed seconds | Expected behavior |
| ---: | --- |
| 0 to 20 | Move east about 44.5 m from longitude 179.9998° to -179.9998°. |
| 20 to 30 | Hold the same position. The distance counter should stay steady. |
| 30 to 50 | Return west to the starting point. Total travel is about 89 m. |

The longitude changes sign near seconds 10 and 40. A line through Greenwich or a sudden jump in speed suggests the app is subtracting longitudes without wrapping the difference. A final displacement near zero is correct because the route ends where it started. Stop simulation when finished.

### Why a log can show 86.5 m for an 89 m route

[Download a real Android 16 emulator trace of this simulated route (CSV)](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/antimeridian-observed.csv). A separate observer app recorded 164 mock fixes from three providers during one GPS Emulator 1.0.15 run. Times are relative to the earliest fix across all three providers. The log includes a few seconds at the endpoint.

| Provider | First fix | Distance between logged fixes |
| --- | ---: | ---: |
| Network | 0.000 s | 88.956 m |
| Fused | 0.003 s | 88.956 m |
| GPS | 1.104 s | 86.496 m |

Filter the CSV to one provider before summing distances. In this run the first GPS fix was already 2.46 m along the route. All three streams crossed the meridian twice, held still during the pause and ended at the same point. Check where your first fix landed before treating a shorter distance as a bug. Callback timing varies between runs.

## Android Studio Emulator

Open the emulator's **Extended controls**, choose **Location**, and use **Load GPX/KML** to import the same file. Leave playback at **Speed 1X**, click **Run**, and compare the reported coordinates. [Android Emulator location controls](https://developer.android.com/studio/run/emulator-extended-controls#location)

This 22 m practice route checks the location stream. To test geofence transitions, choose a radius suitable for your device and use the [geofence route worksheet](https://kapapps-gps-emulator.web.app/bookmarks/#android-studio-route) to generate a crossing and matching checkpoints. Record boundary events and their timestamps separately from the location stream. [Android geofencing guidance](https://developer.android.com/develop/sensors-and-location/location/geofencing)

The [GPS Emulator guide](https://kapapps.com/gps-emulator/) covers first-time setup, the practice download, and the location controls.

## Check recorded fixes offline

[Download the current kit with the checker](https://github.com/kole9273/android-location-test-kit/releases/download/v1.3.0/android-location-test-kit-1.3.0.zip), unzip it and run this example inside the extracted folder with Python 3.9 or newer. No dependencies or uploads are required.

```sh
python check_route.py fixtures/antimeridian-expected.csv fixtures/antimeridian-observed.csv --meters 5
```

The included emulator trace has 149 samples within the route and 15 after it ends. Replace the second CSV with your own trace using elapsed_seconds (or elapsed_s) from playback start, latitude and longitude in decimal degrees. The checker interpolates between expected points on these short routes, taking the short way across 180°. It reports the earliest mismatch and maximum error. Exit codes are 0 for samples within tolerance, 1 for a mismatch and 2 for invalid inputs or no overlap. Missing fixes and geofence callbacks require separate checks.

Add `--max-gap 2` to fail if more than two seconds pass without a sample, including at the start and end of playback. Samples from all providers count together.

### Did GPS stop updating while other providers kept reporting?

Run this on the same recorded trace. Only rows from the GPS provider count toward the distance and interval checks.

```sh
python check_route.py fixtures/antimeridian-expected.csv fixtures/antimeridian-observed.csv --provider gps --max-gap 2
```

The example compares 49 GPS fixes and excludes 5 after the route ends. The longest interval is 1.104 seconds. To reproduce a gap, make a copy of the observed CSV and remove only the three gps rows from 10 through 12 seconds (elapsed time at least 10 and below 13). Run the command on that copy with and without `--provider gps`. The GPS-only check fails with a 4.064-second gap. Network and fused samples keep the combined check below two seconds.

Use the provider column in your observed CSV. Matching ignores case and surrounding spaces. Omit --provider for older traces without this column. Exit code 2 also covers a missing provider column or no matching samples.
