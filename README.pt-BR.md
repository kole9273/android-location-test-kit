# Kit de teste de localização para Android

[English](README.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [Bahasa Indonesia](README.id.md)

Reproduza uma rota GPX de 26 segundos para verificar como um app Android reage a um deslocamento, a uma parada e ao último ponto do trajeto.

**[Instalar o GPS Emulator no Google Play](https://play.google.com/store/apps/details?id=dev.gpsemulator.app&hl=pt-BR&gl=BR&utm_source=github&utm_medium=referral&utm_campaign=android_location_test_kit_ptbr&referrer=utm_source%3Dgithub%26utm_medium%3Dreferral%26utm_campaign%3Dandroid_location_test_kit_ptbr)**. Use um celular de teste com Android 8.0 ou mais recente. O app é gratuito e contém anúncios.

[Guia rápido com a rota GPX no site oficial](https://kapapps.com/gps-emulator/pt-br/).

1. Baixe a [rota de exemplo](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/gps-practice-route.gpx) e o [CSV com as posições esperadas](https://raw.githubusercontent.com/kole9273/android-location-test-kit/main/fixtures/expected-fixes.csv). A rota usa coordenadas fictícias.
2. Nas opções do desenvolvedor do celular, selecione o GPS Emulator como app de localização simulada. Ative o registro de posições no app que você está testando.
3. No menu do mapa do GPS Emulator, abra a reprodução de rotas GPX. Selecione o arquivo de exemplo e use os horários registrados no GPX para a reprodução. Considere a primeira posição recebida como o segundo zero.
4. Confira se as coordenadas ficam iguais do segundo 8 ao 18 e se o app recebe a posição final no segundo 26. Depois, encerre a reprodução no GPS Emulator.

| Tempo decorrido | Latitude | Longitude |
| ---: | ---: | ---: |
| 0 s | 0.120000 | 0.340000 |
| 8 s | 0.120000 | 0.340100 |
| 18 s | 0.120000 | 0.340100 |
| 26 s | 0.120000 | 0.340200 |

[Baixar as três rotas e o verificador offline (ZIP)](https://github.com/kole9273/android-location-test-kit/releases/download/v1.3.0/android-location-test-kit-1.3.0.zip). O [guia completo em inglês](README.md) também explica como verificar posições ausentes e eventos de entrada e saída de uma área delimitada.
