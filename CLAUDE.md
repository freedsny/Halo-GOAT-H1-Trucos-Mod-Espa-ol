# Notas para Claude: cómo arreglar la compilación de Halo C.E GOAT con trucos

## Cómo funciona

- Arriba está el código de GOAT H1: https://github.com/OpenH1/goath1 (tags `build-N`, AGPL-3.0).
- `trucos/trucos.patch` se aplica sobre ese código con `patch -p1 -l` (en la carpeta del código).
- Después, en la misma carpeta, `python3 ../repo/trucos/regenerar_menus.py`:
  - genera los menús con `tools/port_settings.py` de GOAT, con la pestaña TRUCOS;
  - registra las páginas nuevas en `port/assets/menus/menus.json` y sus títulos (`trucos/header_*.png`) en `ce/bitmaps.xml`;
  - pone las palabras de `guide.mode`;
  - pasa al español todos los menús con `trucos/es/menus.json` (inglés → español): en `ce/*.xml` y `model/**` los atributos que se ven (`text`, `help`, `title`, `label`, las listas `strings`/`items`/`shown` y `crumb`) y los elementos `<help>`, `<note>` y `<about>`; en `screens/*.xml`, `label`, `text`, `title`, `detail`, `subtitle` y `hint`, fuera de los comentarios. Los `values=` no se traducen.
  - Si un texto visible no está en el json, o una traducción trae tildes, se detiene (`falla`).
  - dibuja en español los dibujos con letras (`trucos/titulos_es.py`: palabras del menú principal y de campaña, títulos de pantalla de `port/assets/menus/ce` y de `port/assets/titles`, e INFORME DE COMBATE). Esos sí llevan tildes y eñes (la fuente de los títulos las tiene). Si aparece un dibujo con letras que no está en sus tablas, o falta uno, se detiene.
  - pasa al español los textos del código (C) y de la app de Android (Java, `strings.xml`) con `trucos/es/codigo.txt` (`trucos/codigo_es.py`, el de Evolved con sus controles: esqueleto del código igual, mismos `%`, ningún texto que se compare o sea clave). En C sin tildes; en Java y XML con tildes. Si un texto de la tabla ya no está, se detiene.
- `menu_functions.c` (en el parche) quita de la descripción la frase "En linea: lo elige el anfitrion." y la pone abajo del recuadro: las descripciones y el parche tienen que decirla igual (`regenerar_menus.py` lo revisa).
- `.github/workflows/compilar.yml` compila el APK:
  - En `main` sale la versión oficial (Release "Latest", `Halo C.E GOAT con trucos - GOAT H1 build-N (#n)`, paquete `com.openh1.openh1.trucos`, app "Halo C.E GOAT").
  - En `pruebas` sale un borrador privado (`GOAT PRUEBA (pruebas) - GOAT H1 ...`, paquete `com.openh1.openh1.trucos.pruebas`, app "GOAT PRUEBA"). Al subir a `pruebas` compila solo. Sin versión indicada, usa el último tag de arriba.
  - Sin los secretos de firma se detiene: cada APK saldría con otra firma.
  - Se compila sin `GITHUB_REF` ni `CI_BUILD_NUMBER` (sin el actualizador de GOAT, que bajaría el GOAT original) y con `HALO_ANDROID_KEY_ALIAS: halo`.
- `.github/workflows/vigilar.yml` está programado todos los días a las 6:51 a. m. de Colombia (GitHub suele lanzarlo horas después). Si arriba hay una versión nueva, lanza `compilar.yml` en `main` con esa versión. No hace nada mientras no haya una versión oficial: la primera se lanza a mano.
- Si una compilación falla, se abre el issue **"Fallo la compilacion de GOAT"**. Mientras esté abierto, el vigilante no lanza nada.

## Diferencias con la versión de OpenCE

- GOAT dibuja con Vulkan: no existen `d3d8_gl.c` ni `xgpu_post.c`, así que no hay pantalla GRAFICOS ni filas de HDR.
- Todavía no tiene ARMAS AL EMPEZAR.
- Los ajustes van por pestañas (`PAGES` de `tools/port_settings.py`; filas `(texto, clave, valores, ayuda, plataformas)`); TRUCOS es `PAGES["network_setup/cheats"]`, antes de `SETTINGS_TAB_PAGES`.
- Los imports táctiles van en `port/android/android_imports.list`; el bit de escena del teletransporte es `1<<20`.
- MODO FRESCO (`display.cool_mode`, TRUCOS > AJUSTES, en el lugar de la fila de HDR, que no servía en Vulkan): `config_cool_sync` en `port_config.c` escribe de verdad los ajustes bajos al prenderlo (se ven en el menú) y guarda los anteriores en `display.cool_saved`; al apagarlo los devuelve. `preferRefreshRate` en `HaloActivity.java` pone 60 Hz y mira `config.toml` cada 2 segundos.

## El español, por partes

1. Menús, descripciones y pantallas: hecho (`trucos/es/menus.json`).
2. Los dibujos con letras: hecho (`trucos/titulos_es.py`).
3. Código: hecho lo que se ve en un teléfono (`trucos/es/codigo.txt`): toda la app de Android (controles táctiles, lanzador, copias, importador de MCC, actualizador), `menu_functions.c` y sus `.inc` (ajustes, sala, amigos, grupo, cooperativo, 2V2, emparejamiento, controles del anfitrión, buscador de servidores, conexión, teclas, mods...), pausa de MCC, teclado, chat, grupo, votaciones, controles y reglas del anfitrión, Royale, espectador, enlace Spartan, datos del juego, mapas compartidos, subtítulos (quién habla).
   - Ojo con lo que va por la red o se busca letra por letra: "Co-op", "Co-op %s", "Co-op " (browser_coop_difficulty), la descripción del juego que ven los amigos en lobby_menu.inc ("OpenH1 %ld Tick...", "%s on %s", "Campaign on %s"). `codigo_es.py` solo detecta las comparaciones con strcmp y parecidas: antes de traducir algo de una tabla, mirar dónde se usa.
   - Quedan en inglés a propósito: los nombres que también son claves (`server_gametypes.c`, `game_modes_gametypes`, los de las listas de `matchmaking.c`, `host_game_difficulty_names`, que lee la consola), los nombres de mapas, las respuestas a comandos de consola y servidor dedicado, los registros (`platform_log`, `error`), las descripciones de `port_config.c` (config.toml) y lo que solo existe fuera de Android (`first_start.c`, VR: `basic_training.c`, `vr_*.c`, `benchmark.c`).

## Reglas

- Los arreglos van a la rama `pruebas`. **Nunca a `main`** hasta que Freed pruebe el APK de pruebas y diga "pásala".
- Los textos del juego en español van sin tildes ni eñes: las fuentes del juego no las tienen.
- Nada de datos de Bungie ni de Microsoft en el repositorio: ni mapas, ni la ISO, ni archivos del juego.
- Los secretos de firma (`ANDROID_KEYSTORE_*`) nunca se escriben, se muestran ni se guardan.
- Nunca quitar ni aflojar los controles de `regenerar_menus.py` para que algo pase.
- Un archivo del parche tiene un espacio en la ruta (`source/saved games/game_state.c`); `herramientas/rehacer_parche.py` lo escribe bien.
- Mensajes de commit en español, sin tildes, explicando qué se arregló.
- GitHub GraphQL no funciona en estas sesiones: usar `gh api` (REST).
  - `gh release download` y `gh run view` no sirven.
  - Para el log: `gh api repos/freedsny/Halo-GOAT-H1-Trucos-Mod-Espa-ol/actions/runs/<id>/jobs` y luego `gh api repos/freedsny/Halo-GOAT-H1-Trucos-Mod-Espa-ol/actions/jobs/<job_id>/logs`.

## Si la compilación falla

1. **Leer el log** de la ejecución que falló (el enlace está en el issue) y ver en qué paso falló:
   - **"Llave de firma":** faltan los secretos `ANDROID_KEYSTORE_BASE64` y `ANDROID_KEYSTORE_PASSWORD`. Los pone Freed en Settings > Secrets and variables > Actions; nunca se piden ni se escriben aquí.
   - **"Aplicar los trucos", en `patch`:** el parche ya no entra en la versión nueva de arriba. Ver el paso 2.
   - **"Aplicar los trucos", en `regenerar_menus.py`:** GOAT agregó o cambió un texto (sale en el error), o cambió algo que el script busca. Ver el paso 3.
   - **Al compilar (cmake, ninja, gradle):** el código del parche ya no compila con la versión nueva. Ver el paso 2 y corregir el código.
   - **Error de red o del runner:** volver a lanzar la ejecución (`gh api -X POST .../actions/runs/<id>/rerun`) antes de tocar nada.
2. **Rehacer el parche sobre la versión nueva.** VIEJA es la versión de la última Release oficial y NUEVA la de la compilación que falló:
   ```
   git clone --depth 1 --branch build-VIEJA https://github.com/OpenH1/goath1.git vieja
   cp -r vieja vieja-trucos && (cd vieja-trucos && patch -p1 -l < ../repo/trucos/trucos.patch)
   git clone --depth 1 --branch build-NUEVA https://github.com/OpenH1/goath1.git nueva
   cp -r nueva nueva-trucos && (cd nueva-trucos && patch -p1 -l --merge < ../repo/trucos/trucos.patch)
   ```
   - Resolver a mano cada conflicto: los marcadores `<<<<<<<` que deja `--merge`, o los archivos `.rej`. Borrar los `.orig` antes de rehacer el parche.
   - Para cada conflicto, mirar qué cambió arriba (`diff -u vieja/ARCHIVO nueva/ARCHIVO`) y qué hacía el parche (`vieja-trucos/ARCHIVO`), y llevar la misma intención al código nuevo.
   - Si arriba ya arreglaron lo mismo que un trozo del parche, quitar ese trozo.
   - Luego: `python3 repo/herramientas/rehacer_parche.py nueva nueva-trucos repo/trucos/trucos.patch`. Avisa si un archivo dejó de estar en el parche: confirmar que es a propósito.
3. **Traducciones:** agregar a `trucos/es/menus.json` cada texto nuevo que diga el error (la clave es el texto tal como está en el XML, con sus `&apos;`/`&quot;`; el valor, en español sin tildes, con los mismos `|`, `\n`, `›` y marcadores `{...}`, `%s`).
4. **Comprobar antes de subir:**
   - En una copia limpia de `nueva`, aplicar `patch -p1 -l < repo/trucos/trucos.patch` sin errores.
   - En esa misma copia, correr `python3 ../repo/trucos/regenerar_menus.py`. Tiene que terminar sin errores.
5. **Subir a `pruebas`** y esperar la compilación de pruebas en Actions. Si sale bien, revisar el APK del borrador:
   - Bajarlo con `gh api -H 'Accept: application/octet-stream' repos/freedsny/Halo-GOAT-H1-Trucos-Mod-Espa-ol/releases/assets/<id>`.
   - Paquete `com.openh1.openh1.trucos.pruebas`, por ejemplo con androguard.
   - Los textos en español (por ejemplo `TRUCOS`, `DEL SISTEMA`) dentro de `assets/openh1.assets`.
6. **Comentar en el issue** qué falló y qué se cambió. **No cerrarlo:** se cierra cuando Freed diga "pásala" y la versión oficial compile bien. Si se cierra antes, el vigilante vuelve a compilar `main` con el parche viejo y falla otra vez.
