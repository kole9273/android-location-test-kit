# Geofence dwell test log

Copy this sheet for each run. Use fictional test coordinates and attach only logs you are authorized to share.

- Device and Android version:
- App under test and build:
- Location test tool and version:
- Run date and time zone:
- App state: foreground / background
- Location permission and battery setting:
- Geofence radius: 105 m
- Geofence center: 0.0000°, 0.3400°
- Dwell delay configured in the app under test:
- Playback: geofence-dwell.gpx at recorded speed

Record elapsed time from the first test fix. The reference times describe the route samples. Record callback delivery in the last column even when it comes later or is missing.

| Checkpoint | Reference route sample | Observed fix time or gap | Callback type and elapsed time |
| --- | --- | --- | --- |
| First inside sample | 21 s | | |
| Arrival at the center | 30 s | | |
| Stationary hold | 30–210 s | | |
| First outside sample | 220 s | | |
| Playback end | 250 s | | |

- Did the app report entry, dwell and exit as expected?
- Were callbacks missing, late, duplicated or out of order?
- Did the foreground and background runs behave differently?
- Can another tester reproduce the result with this device and configuration?

Use the [dwell route and CSV](README.md#test-a-geofence-visit-with-a-three-minute-stop) to review the expected path. For Android delivery behavior, see [the official geofencing guide](https://developer.android.com/develop/sensors-and-location/location/geofencing).
