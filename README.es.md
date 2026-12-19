# Pruebas de ubicación en Android con GPS Emulator

[English guide](README.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Bahasa Indonesia](README.id.md)

Prueba cómo responde tu app cuando el teléfono se detiene, cambia de rumbo o cruza el meridiano de 180°. Las rutas usan coordenadas ficticias.

**[Instala GPS Emulator desde Google Play](https://play.google.com/store/apps/details?id=dev.gpsemulator.app&hl=es-419&utm_source=github&utm_medium=referral&utm_campaign=android_location_test_kit_es&referrer=utm_source%3Dgithub%26utm_medium%3Dreferral%26utm_campaign%3Dandroid_location_test_kit_es)** en un teléfono de prueba con Android 8.0 o posterior. La app es gratuita e incluye anuncios.

[Descargar tres rutas y el comprobador sin conexión (ZIP)](https://github.com/kole9273/android-location-test-kit/releases/download/v1.3.0/android-location-test-kit-1.3.0.zip) · Descomprime el archivo y abre una ruta GPX en GPS Emulator. Los CSV contienen las posiciones de referencia.

Si lees esta guía en una computadora, escanea el código con el teléfono de prueba.

<img src="install-es.png" width="230" height="230" alt="Abrir GPS Emulator en Google Play">

## Prepara el teléfono

1. En las opciones para desarrolladores de Android, selecciona GPS Emulator como app de ubicación simulada. Si no encuentras la opción, consulta la [guía de configuración en español](https://kapapps-gps-emulator.web.app/es/).
2. Descarga una de las rutas en el teléfono. Si el navegador muestra el texto del archivo, guarda el enlace en Descargas con la extensión GPX.
3. Abre la app que quieres probar y empieza a registrar las posiciones. En el menú del mapa de GPS Emulator, elige **Reproducir ruta GPX** (*Play GPX route*) y abre el archivo.
4. Selecciona **Usar los horarios del archivo**, elige **Como se grabó** (*As recorded*) y pulsa **Iniciar ruta** (*Start route*). Cuenta los segundos a partir de la primera posición que recibas. Al terminar, pulsa la **X** para detener la simulación.

## Ruta de 26 segundos con una pausa

[Descargar GPX](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/gps-practice-route.gpx) · [Descargar posiciones esperadas en CSV](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/expected-fixes.csv)

| Segundo | Latitud | Longitud | Qué comprobar |
| ---: | ---: | ---: | --- |
| 0 | 0.120000 | 0.340000 | Inicio |
| 8 | 0.120000 | 0.340100 | Empieza la pausa |
| 18 | 0.120000 | 0.340100 | Termina la pausa |
| 26 | 0.120000 | 0.340200 | Posición final |

Comprueba que el marcador se quede quieto durante diez segundos y que tu app muestre la posición final.

## Prueba tres entradas y salidas de una geocerca

[Descargar GPX](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/three-round-trips.gpx) · [Posiciones previstas cada segundo (CSV)](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/three-round-trips.csv)

En la app que quieres probar, crea una geocerca circular con centro en la latitud **0,0000** y la longitud **0,3400**, con un radio de **105 m**. En GPS Emulator, selecciona **Reproducir ruta GPX**, abre el archivo y elige **Como se grabó**. Deja **Ida y vuelta** desactivado. El archivo ya incluye tres viajes de ida y vuelta.

La ruta empieza 222 m al este del centro. Cada tramo dura 20 segundos y termina con una pausa de 10 segundos. Desde el inicio de la reproducción, las primeras muestras dentro del círculo corresponden a los segundos **11, 71 y 131**. Las primeras muestras de vuelta al exterior corresponden a los segundos **40, 100 y 160**. Detén la simulación a los 180 segundos.

En una prueba local de JVM, GPS Emulator 1.0.18 leyó el GPX y reprodujo las 181 posiciones previstas en el CSV. El CSV describe el recorrido. Registra los avisos de Android por separado. [En segundo plano pueden tardar varios minutos](https://developer.android.com/develop/sensors-and-location/location/geofencing?hl=es-419), así que una visita breve puede pasar entre dos actualizaciones. Para pasar más tiempo dentro del círculo, sigue la [guía de ida y vuelta](https://kapapps-gps-emulator.web.app/es/#geofence) a menor velocidad.

## Ruta de 50 segundos que cruza el meridiano de 180°

[Descargar GPX de ida y vuelta](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/antimeridian.gpx)

[Posiciones de referencia por segundo (CSV)](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/antimeridian-expected.csv)

Los valores +180° y -180° representan el mismo meridiano. Compara el tiempo transcurrido desde el inicio de la ruta. Tu app puede recibir actualizaciones a otros intervalos.

| Segundos | Movimiento esperado |
| ---: | --- |
| 0 a 20 | Avanza unos 44,5 m hacia el este, de 179,9998° a -179,9998° de longitud. |
| 20 a 30 | La posición se mantiene fija. |
| 30 a 50 | Regresa hacia el oeste hasta el punto de partida. |

La longitud cambia de signo cerca de los segundos 10 y 40. Si el mapa dibuja una línea que atraviesa Greenwich, revisa cómo calculas la diferencia entre longitudes al cruzar los 180°. La distancia recorrida es de unos 89 m y el desplazamiento final es cero.

### Por qué el registro puede mostrar 86,5 m en una ruta de 89 m

[Descarga un registro de la ruta simulada en un emulador con Android 16 (CSV)](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/antimeridian-observed.csv). Una app independiente registró 164 posiciones simuladas de tres proveedores durante una prueba con GPS Emulator 1.0.15. Los tiempos se miden desde la primera posición recibida entre los tres proveedores. El registro incluye unos segundos en el punto final.

| Proveedor | Primera posición | Distancia entre posiciones registradas |
| --- | ---: | ---: |
| Red (network) | 0,000 s | 88,956 m |
| Combinado (fused) | 0,003 s | 88,956 m |
| GPS | 1,104 s | 86,496 m |

Filtra el CSV por proveedor antes de sumar las distancias. En esta prueba, la primera posición del GPS ya estaba a 2,46 m del inicio. Los tres proveedores registraron dos cruces, la pausa y el mismo punto final. Si la distancia parece corta, comprueba primero dónde comenzó el registro. Los tiempos pueden variar entre pruebas.

## Compara posiciones sin conexión

[Descarga el kit actual con el comprobador](https://github.com/kole9273/android-location-test-kit/releases/download/v1.3.0/android-location-test-kit-1.3.0.zip), descomprime el archivo y ejecuta este ejemplo en la carpeta extraída con Python 3.9 o posterior. No necesitas instalar paquetes ni subir datos.

```sh
python check_route.py fixtures/antimeridian-expected.csv fixtures/antimeridian-observed.csv --meters 5
```

El registro del emulador contiene 149 muestras durante la ruta y 15 después. Sustituye el segundo CSV por tu registro con las columnas elapsed_seconds (o elapsed_s) desde el inicio de la reproducción, latitude y longitude en grados decimales. El programa interpola entre puntos de estas rutas cortas y cruza el meridiano de 180° por el camino más corto. Indica la primera desviación y el error máximo. El código de salida es 0 si las muestras cumplen la tolerancia, 1 si hay desviaciones y 2 si los datos son inválidos o no coinciden en el tiempo. Comprueba por separado las muestras ausentes y los eventos de geocerca.

Añade `--max-gap 2` para fallar si pasan más de dos segundos sin muestras, incluidos los extremos de la ruta. Se combinan todos los proveedores.

### ¿Dejó de actualizarse el GPS mientras otros proveedores seguían enviando datos?

Usa el mismo registro. Solo las filas del proveedor GPS cuentan para las pruebas de distancia e intervalo.

```sh
python check_route.py fixtures/antimeridian-expected.csv fixtures/antimeridian-observed.csv --provider gps --max-gap 2
```

El ejemplo compara 49 posiciones GPS y excluye 5 posteriores al final de la ruta. El intervalo más largo es de 1,104 segundos. Para reproducir una interrupción, haz una copia del CSV de observaciones y elimina solo las tres filas de gps con tiempos mayores o iguales a 10 y menores que 13 segundos. Ejecuta el comando con esa copia, primero con `--provider gps` y luego sin esa opción. La prueba de GPS detecta una pausa de 4,064 segundos. Las muestras de network y fused mantienen el intervalo combinado por debajo de dos segundos.

Usa la columna provider del CSV de observaciones. La comparación ignora las mayúsculas y los espacios al principio y al final. Omite --provider si tu archivo no tiene esa columna. Si pides un proveedor y falta la columna o no hay coincidencias, el programa termina con el código 2.
