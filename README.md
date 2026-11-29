# Halo C.E GOAT con trucos (GOAT H1 en español, con trucos)

Versión de **Halo: Combat Evolved para Android** hecha sobre **[GOAT H1 (OpenH1)](https://github.com/OpenH1/goath1)**, con el **menú de trucos**, la **flecha guía** y el **HUD** de [Halo C.E con trucos](https://github.com/freedsny/Halo-CE-Android-Trucos-Mods-OpenCE), y con todo **en español**.

GOAT H1 es otro port de Halo CE para Android, con sus propios controles táctiles, soporte de control y gráficos con Vulkan. [Halo C.E con trucos](https://github.com/freedsny/Halo-CE-Android-Trucos-Mods-OpenCE) sigue sobre OpenCE y [Halo C.E Evolved](https://github.com/freedsny/Halo-Content-Evolved-Spanishf-Mods) sobre Content Evolved; esta es una tercera app que se instala al lado de las otras.

**Creador: freddVelp ([@freedsny](https://github.com/freedsny)).**

> Proyecto no oficial de un aficionado. No tiene relación con Microsoft, Xbox Game Studios, Halo Studios, Activision ni Bungie. Halo y Halo: Combat Evolved son marcas de Microsoft Corporation. **No incluye el juego**: necesitas tu propia copia, como pide GOAT H1.

## Qué incluye

- **La pestaña TRUCOS** dentro de los ajustes de GOAT H1, con las mismas pantallas de la versión con OpenCE:

  | Pantalla | Qué tiene |
  |---|---|
  | **TRUCOS** | Munición infinita, sin recargar, súper salto, modo dios, matar de un golpe, medusa, jetpack, poseer al chocar, sentir el daño de otros |
  | **ARMAS, LINTERNA Y MAS** | Todas las armas, todos los vehículos, un arma, un vehículo, todos los powerups, sobrescudo infinito, camuflaje, luz infinita, linterna amplia, teletransporte |
  | **MAS TRUCOS** | Forzar punto de control, sin daño por caída, no caer del vehículo, traer armas de otras misiones, tercera persona |
  | **HUD: ESTILO** | HUD moderno (viene encendido) |
  | **HUD: RADAR, ESCUDO, VIDA, MUNICION, GRANADAS** | Radar redondo, su tamaño y el barrido, y mover cada parte del HUD |
  | **GUIA** | Flecha guía: apagada, auto, objetivo de la misión, aliado o enemigo cercano |
  | **AJUSTES** | **Modo fresco**, idioma del juego, desbloquear niveles, animaciones mejoradas, bots, aviso PRACTICE |

- **La flecha guía** con el modo **AUTO**: va al objetivo de la misión, a los enemigos que faltan (con **QUEDAN N**) o, si tu arma se queda sin balas, a un arma cercana (flecha verde). Avisa **SUBE** o **BAJA** cuando el objetivo está en otro piso, y muestra el **OBJETIVO** de la misión en un recuadro a la izquierda un rato y luego cada tanto.
- **MODO FRESCO** (TRUCOS > AJUSTES), prendido de fábrica, para que el teléfono no se caliente. Al prenderlo cambia de verdad tus ajustes de VIDEO, y en el menú se ve lo que puso:
  - la pantalla a 60 Hz y el juego a sus 30 cuadros originales, con V-Sync y el ahorro de batería de GOAT H1;
  - la resolución de dibujo al 60% como máximo;
  - los gráficos clásicos: sin suavizado, texturas nítidas, luz por píxel, luces mejoradas, oclusión ambiental, trazado de rayos ni sombras de contacto.

  Guarda lo que tenías antes. En OFF te lo devuelve, y la pantalla vuelve a su frecuencia más alta en unos segundos (la resolución, al volver a abrir el juego). Si mientras está prendido cambias algo en VIDEO, ese cambio se respeta.
- **El editor del HUD con el dedo** dentro de los controles táctiles de GOAT H1, y el botón **Ir** del teletransporte.

Cómo funciona cada truco y cada opción está explicado en el [README principal](https://github.com/freedsny/Halo-CE-Android-Trucos-Mods-OpenCE#readme).

### Lo que cambia frente a la versión con OpenCE
- **No tiene la pantalla GRAFICOS** ni las opciones de HDR: GOAT H1 dibuja con Vulkan y trae sus propios ajustes de video. En AJUSTES, el lugar de HDR lo tiene MODO FRESCO.
- **No tiene ESCOGER ARMAS AL EMPEZAR** (la pantalla ARMAS al empezar una misión) todavía.
- **No busca actualizaciones** por su cuenta: las versiones nuevas salen de este repositorio (ver [Actualización automática](#actualización-automática)).

## Todo en español

Se está pasando **todo** lo que está en inglés al español, por partes. Los textos del juego van sin tildes ni eñes, porque la fuente del juego no las tiene.

| Parte | Qué traduce | Estado |
|---|---|---|
| **1. Menús y ajustes** | Los 2.895 textos de los menús de GOAT H1: campaña, multijugador, sala, amigos, video, audio, controles, red, los mensajes de la partida, las descripciones de cada opción (el recuadro de la derecha), la pausa, los perfiles y las demás pantallas. ON/OFF sale como SI/NO | **Hecho** |
| **2. Títulos y menú principal** | Los 136 dibujos con letras: las palabras del menú principal (CAMPAÑA, MULTIJUGADOR, AJUSTES, SALIR...), las de la campaña, los títulos de cada pantalla e INFORME DE COMBATE | **Hecho** |
| **3. Controles táctiles, la app y el código** | Los botones y ventanas de los controles táctiles, el lanzador, las copias de seguridad, el importador de MCC y unos 1.400 textos que el juego escribe en pantalla: sala, amigos, grupo, cooperativo, buscador de servidores, conexión, chat, votaciones, controles del anfitrión, Royale, teclas, mods... | **Hecho** |

Si una versión nueva de GOAT H1 agrega un texto que no está traducido, la compilación se detiene y dice cuál es, para que nada quede en inglés sin que se note.

Quedan en inglés, a propósito, los nombres que el juego también usa por dentro (algunos modos de juego y listas de partidas), los nombres de los mapas y los mensajes de la consola y del servidor dedicado.

## Cómo conseguir el APK

1. Entra a **Releases** de este repositorio.
2. Descarga el APK de la versión más reciente ("Latest"). Su nombre lleva la versión de GOAT H1 y el número de la versión, por ejemplo `HaloCE-GOAT-trucos-build-2552-n7.apk`.
3. Instálalo. Se llama **Halo C.E GOAT** (paquete `com.openh1.openh1.trucos`) y es **otra app**: se instala al lado de Halo C.E, de Halo C.E Evolved y del GOAT H1 original sin reemplazarlos, con su propia carpeta y sus propias partidas.
4. Va firmada siempre con la misma llave, así que cada APK nuevo se instala encima del anterior sin borrar la partida.

Para compilar una versión nueva a mano: **Actions > Compilar Halo C.E GOAT con trucos (APK) > Run workflow**. Por defecto usa la última versión de GOAT H1; también puedes escribir una, por ejemplo `build-2552`.

### Actualización automática
Cada día, GitHub revisa si GOAT H1 sacó una versión nueva (**Actions > Vigilar versiones nuevas de GOAT H1**). Si la hay, la compila con los trucos y el español, y la publica sola.

Si una compilación falla (por ejemplo, porque GOAT H1 cambió algo que toca el parche), se abre el aviso **"Fallo la compilacion de GOAT"** en **Issues**. Mientras esté abierto no se vuelve a intentar sola; tu versión anterior sigue funcionando.

### Versiones de prueba
Los cambios nuevos se prueban primero en la rama **`pruebas`**. Lo que se compila desde ahí es **privado**: sale en **Releases** como **borrador**, que solo ve el dueño del repositorio, y es otra app más, **"GOAT PRUEBA"** (paquete `com.openh1.openh1.trucos.pruebas`). Cuando la prueba sale bien, el cambio pasa a `main`.

## Cómo está hecho este repositorio

No es un fork de GOAT H1: solo guarda los cambios, y GitHub Actions los aplica al código de GOAT H1 y compila el APK.

| Archivo | Para qué sirve |
|---|---|
| `.github/workflows/compilar.yml` | Descarga GOAT H1, aplica los trucos y el español, compila y publica el APK |
| `.github/workflows/vigilar.yml` | Revisa cada día si hay una versión nueva de GOAT H1 y la compila |
| `trucos/trucos.patch` | Los cambios al código de GOAT H1: trucos, flecha guía, HUD, la pestaña TRUCOS, el recuadro de ayuda en español y los controles táctiles |
| `trucos/regenerar_menus.py` | Genera los menús de GOAT H1 con la pestaña TRUCOS, registra sus títulos y pasa todos los menús al español, con sus controles |
| `trucos/es/menus.json` | Las traducciones de los menús: cada texto en inglés y su texto en español |
| `trucos/titulos_es.py` | Dibuja en español los títulos y las palabras del menú principal |
| `trucos/es/codigo.txt`, `trucos/codigo_es.py` | Los textos del código del juego y de la app de Android, en español, con sus controles |
| `trucos/header_*.png` | Los títulos TRUCOS, HUD, AJUSTES y GUIA |
| `herramientas/rehacer_parche.py` | Rehace `trucos.patch` cuando hay que ajustarlo a una versión nueva de GOAT H1 |
| `LICENSE` | La licencia GNU AGPL v3, la misma de GOAT H1 |

## Créditos y licencia

- **GOAT H1**: [OpenH1/goath1](https://github.com/OpenH1/goath1), bajo la licencia **GNU AGPL v3**. Los cambios de este repositorio se comparten bajo esa misma licencia (ver [LICENSE](LICENSE)).
- **OpenCE**: [OpenCommunityEdition/OpenCE](https://github.com/OpenCommunityEdition/OpenCE), de donde vienen los trucos de la versión principal.
- Trucos, flecha guía, HUD, traducción al español y compilación automática: **freddVelp** ([@freedsny](https://github.com/freedsny)).
- Halo: Combat Evolved © Microsoft Corporation.
