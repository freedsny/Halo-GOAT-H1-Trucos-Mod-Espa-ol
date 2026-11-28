"""Los titulos y las palabras del menu que GOAT H1 tiene como dibujos (PNG), dibujados
otra vez en espanol con la fuente de los titulos (port/assets/fonts/OpenCE-Regular.ttf),
en el mismo estilo:

- las palabras del menu principal y de sus pantallas (CAMPANA, AJUSTES, SALIR...):
  azul tenue sin elegir (__0) y blanca con brillo azul elegida (__1);
- los titulos de cada pantalla (512x64, o 1024x64): las letras azules sobre la placa
  oscura difuminada, como tools/ce_menus.py (title) y port_settings.title_backdrop;
- los de port/assets/titles (los que reemplazan los dibujos del ui.map, por su CRC);
- POSTGAME CARNAGE REPORT: se le borran las letras (rellenando con la placa de
  atras) y se le escriben las nuevas encima.

Lo usa regenerar_menus.py, en la carpeta del codigo de GOAT H1. Los dibujos si
pueden llevar tildes y enes: la fuente de los titulos las tiene (se revisa).
Necesita pillow, numpy y scipy."""
import json
import pathlib

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import binary_dilation, gaussian_filter

FUENTE = pathlib.Path("port/assets/fonts/OpenCE-Regular.ttf")
CE = pathlib.Path("port/assets/menus/ce")
TITULOS = pathlib.Path("port/assets/titles")

# ingles -> espanol (los dibujos de GOAT H1 en ingles; se revisa que no falte ninguno)
TEXTOS = {
    # palabras del menu (menu_*, item_*)
    "CAMPAIGN": "CAMPAÑA",
    "MULTIPLAYER": "MULTIJUGADOR",
    "SETTINGS": "AJUSTES",
    "QUIT": "SALIR",
    "CO-OP": "COOPERATIVO",
    "PRO 2V2": "PRO 2V2",
    "SOLO": "UN JUGADOR",
    "VR TUTORIAL": "TUTORIAL DE VR",
    "VERSUS": "COMPETITIVO",
    "BACK": "ATRÁS",
    "CONTINUE": "CONTINUAR",
    "LOAD GAME": "CARGAR PARTIDA",
    "NEW GAME": "NUEVA PARTIDA",
    "GAME DEMOS": "DEMOS DEL JUEGO",
    # titulos de pantalla
    "CHOOSE MISSION": "ELIGE LA MISIÓN",
    "HOST CONTROLS": "CONTROLES DEL ANFITRIÓN",
    "MODS": "MODS",
    "PLAYER 2 PROFILE": "PERFIL DEL JUGADOR 2",
    "JOIN BY LINK": "ENTRAR CON ENLACE",
    "LOCAL NETWORK": "RED LOCAL",
    "PASSWORD": "CONTRASEÑA",
    "SERVER BROWSER": "BUSCAR SERVIDOR",
    "ADD PLAYER": "AGREGAR JUGADOR",
    "GAME LOBBY": "SALA DE JUEGO",
    "CO-OP OPTIONS": "OPCIONES COOPERATIVO",
    "MAP SHARING": "COMPARTIR MAPAS",
    "VOICE AND VOTING": "VOZ Y VOTACIÓN",
    "SUBTITLES & ADVANCED AUDIO": "SUBTÍTULOS Y AUDIO AVANZADO",
    "MULTIPLAYER AUDIO": "AUDIO MULTIJUGADOR",
    "KEY BINDINGS": "TECLAS",
    "CONTROLLER BUTTONS": "BOTONES DEL CONTROL",
    "CONTROLLER LAYOUTS": "DISTRIBUCIONES DEL CONTROL",
    "BUTTON REMAPPING": "CAMBIAR BOTONES",
    "ADVANCED STICK SETTINGS": "AJUSTES AVANZADOS DE STICKS",
    "GYRO & FLICK STICK": "GIROSCOPIO Y FLICK STICK",
    "CONTROLLER": "CONTROL",
    "SPARTAN LINK": "ENLACE SPARTAN",
    "STREAMER MODE": "MODO STREAMER",
    "STREAMING & SPEEDRUN": "TRANSMISIÓN Y SPEEDRUN",
    "DISCORD ACCOUNT": "CUENTA DE DISCORD",
    "GAMEPLAY": "JUEGO",
    "MCC PACKAGES": "PAQUETES DE MCC",
    "ADVANCED GRAPHICS": "GRÁFICOS AVANZADOS",
    "BRIGHTNESS": "BRILLO",
    "FIRST PERSON": "PRIMERA PERSONA",
    "WEAPON & BODY": "ARMA Y CUERPO",
    "WEAPON POSITION": "POSICIÓN DEL ARMA",
    "FRAME RATE & SYNC": "CUADROS Y SINCRONÍA",
    "EXPERIMENTAL": "EXPERIMENTAL",
    "PERFORMANCE TOOLS": "HERRAMIENTAS DE RENDIMIENTO",
    "SCREEN LAYOUT": "DISPOSICIÓN DE PANTALLA",
    "VR CONTROLS": "CONTROLES DE VR",
    "VR DISPLAY": "PANTALLA DE VR",
    "CHOOSE DIFFICULTY": "ELIGE LA DIFICULTAD",
    "SELECT GAMETYPE": "ELIGE EL MODO DE JUEGO",
    "DIRECT IP": "IP DIRECTA",
    "FILTERS": "FILTROS",
    "INTERNET LOBBY": "SALA EN INTERNET",
    "LAN LOBBY": "SALA EN RED LOCAL",
    "SELECT MAP": "ELIGE EL MAPA",
    "SERVER SETUP": "CONFIGURAR SERVIDOR",
    "SELECT PROFILE": "ELEGIR PERFIL",
    "INDICATOR OPTIONS": "OPCIONES DE INDICADORES",
    "ITEM OPTIONS": "OPCIONES DE OBJETOS",
    "GAMETYPE NAME": "NOMBRE DEL MODO",
    "PLAYER OPTIONS": "OPCIONES DE JUGADOR",
    "STEP 1: SELECT GAME": "PASO 1: ELIGE EL JUEGO",
    "EDIT MULTIPLAYER GAMETYPE": "EDITAR MODO MULTIJUGADOR",
    "STEP 2: SET GAME RULES": "PASO 2: REGLAS DEL JUEGO",
    "SELECT GAMETYPE TO EDIT": "ELIGE EL MODO A EDITAR",
    "TEAMPLAY OPTIONS": "OPCIONES DE EQUIPO",
    "VEHICLE OPTIONS": "OPCIONES DE VEHÍCULOS",
    "AUDIO SETUP": "AUDIO",
    "MULTIPLAYER COLOR": "COLOR MULTIJUGADOR",
    "CONTROLLER SETUP": "CONTROL",
    "CONTROLS SETUP": "CONTROLES",
    "EDIT PROFILE SETTINGS": "AJUSTES DEL PERFIL",
    "MOUSE SETUP": "RATÓN",
    "PROFILE NAME": "NOMBRE DEL PERFIL",
    "NETWORK SETUP": "RED",
    "VIDEO SETUP": "VIDEO",
    "LOAD LEVEL": "CARGAR NIVEL",
    "SELECT TEAMS": "ELIGE LOS EQUIPOS",
    "ENLISTED PLAYERS": "JUGADORES INSCRITOS",
    "SYSTEM LINK GAMES": "PARTIDAS EN RED LOCAL",
    "SELECT PROFILE: PLAYER 1": "ELEGIR PERFIL: JUGADOR 1",
    "SELECT PROFILE: PLAYER 2": "ELEGIR PERFIL: JUGADOR 2",
    "SELECT PROFILE TO EDIT": "ELIGE EL PERFIL A EDITAR",
    "ADVANCED CONTROLS": "CONTROLES AVANZADOS",
    "POSTGAME CARNAGE REPORT": "INFORME DE COMBATE",
}

# los dibujos de port/assets/menus/ce que tienen letras: su ruta (sin .png ni __N) y su
# texto en ingles. Los menu_* e item_* son palabras del menu (dos estados); los demas,
# titulos de pantalla
CE_DIBUJOS = {
    "port/main_menu/campaign/header_campaign": "CAMPAIGN",
    "port/main_menu/campaign/header_missions": "CHOOSE MISSION",
    "port/main_menu/doubles/header_doubles": "PRO 2V2",
    "port/main_menu/host_controls/header_host_controls": "HOST CONTROLS",
    "port/main_menu/mods/header_mods": "MODS",
    "port/main_menu/multiplayer_type_select/coop/header_player_2": "PLAYER 2 PROFILE",
    "port/main_menu/multiplayer_type_select/join_game/header_direct_link": "JOIN BY LINK",
    "port/main_menu/multiplayer_type_select/join_game/header_local_network": "LOCAL NETWORK",
    "port/main_menu/multiplayer_type_select/join_game/header_password": "PASSWORD",
    "port/main_menu/multiplayer_type_select/join_game/header_server_browser": "SERVER BROWSER",
    "port/main_menu/multiplayer_type_select/lobby/header_add_player": "ADD PLAYER",
    "port/main_menu/multiplayer_type_select/lobby/header_lobby": "GAME LOBBY",
    "port/main_menu/multiplayer_type_select/server_settings/coop_options/header_coop_options": "CO-OP OPTIONS",
    "port/main_menu/multiplayer_type_select/server_settings/map_share_options/header_map_share_options": "MAP SHARING",
    "port/main_menu/multiplayer_type_select/server_settings/voice_options/header_voice_options": "VOICE AND VOTING",
    "port/main_menu/settings/header_settings": "SETTINGS",
    "port/main_menu/settings_select/player_setup/player_profile_edit/audio_settings/advanced_audio/header_advanced_audio": "SUBTITLES & ADVANCED AUDIO",
    "port/main_menu/settings_select/player_setup/player_profile_edit/audio_settings/voice_chat/header_voice_chat": "MULTIPLAYER AUDIO",
    "port/main_menu/settings_select/player_setup/player_profile_edit/controls_setup/header_key_bindings": "KEY BINDINGS",
    "port/main_menu/settings_select/player_setup/player_profile_edit/gamepad_setup/button_remapping/controller_buttons/header_controller_buttons": "CONTROLLER BUTTONS",
    "port/main_menu/settings_select/player_setup/player_profile_edit/gamepad_setup/button_remapping/controller_layouts/header_controller_layouts": "CONTROLLER LAYOUTS",
    "port/main_menu/settings_select/player_setup/player_profile_edit/gamepad_setup/button_remapping/header_button_remapping": "BUTTON REMAPPING",
    "port/main_menu/settings_select/player_setup/player_profile_edit/gamepad_setup/dead_zones/header_dead_zones": "ADVANCED STICK SETTINGS",
    "port/main_menu/settings_select/player_setup/player_profile_edit/gamepad_setup/gyro/header_gyro": "GYRO & FLICK STICK",
    "port/main_menu/settings_select/player_setup/player_profile_edit/gamepad_setup/header_gamepad_setup": "CONTROLLER",
    "port/main_menu/settings_select/player_setup/player_profile_edit/interface_settings/campaign/header_campaign": "CAMPAIGN",
    "port/main_menu/settings_select/player_setup/player_profile_edit/interface_settings/spartan_link/header_spartan_link": "SPARTAN LINK",
    "port/main_menu/settings_select/player_setup/player_profile_edit/interface_settings/streamer_mode/header_streamer_mode": "STREAMER MODE",
    "port/main_menu/settings_select/player_setup/player_profile_edit/interface_settings/streaming/header_streaming": "STREAMING & SPEEDRUN",
    "port/main_menu/settings_select/player_setup/player_profile_edit/network_setup/discord_account/header_discord_account": "DISCORD ACCOUNT",
    "port/main_menu/settings_select/player_setup/player_profile_edit/network_setup/gameplay/header_gameplay": "GAMEPLAY",
    "port/main_menu/settings_select/player_setup/player_profile_edit/network_setup/mcc_packages/header_mcc_packages": "MCC PACKAGES",
    "port/main_menu/settings_select/player_setup/player_profile_edit/video_settings/advanced/header_advanced_graphics": "ADVANCED GRAPHICS",
    "port/main_menu/settings_select/player_setup/player_profile_edit/video_settings/brightness/header_brightness": "BRIGHTNESS",
    "port/main_menu/settings_select/player_setup/player_profile_edit/video_settings/first_person/header_first_person": "FIRST PERSON",
    "port/main_menu/settings_select/player_setup/player_profile_edit/video_settings/first_person/weapon_body/header_weapon_body": "WEAPON & BODY",
    "port/main_menu/settings_select/player_setup/player_profile_edit/video_settings/first_person/weapon_position/header_weapon_position": "WEAPON POSITION",
    "port/main_menu/settings_select/player_setup/player_profile_edit/video_settings/frame_rate/header_frame_rate": "FRAME RATE & SYNC",
    "port/main_menu/settings_select/player_setup/player_profile_edit/video_settings/frame_rate/experimental/header_experimental": "EXPERIMENTAL",
    "port/main_menu/settings_select/player_setup/player_profile_edit/video_settings/frame_rate/performance_tools/header_performance_tools": "PERFORMANCE TOOLS",
    "port/main_menu/settings_select/player_setup/player_profile_edit/video_settings/screen_layout/header_screen_layout": "SCREEN LAYOUT",
    "port/main_menu/settings_select/player_setup/player_profile_edit/vr_controls/header_vr_controls": "VR CONTROLS",
    "port/main_menu/settings_select/player_setup/player_profile_edit/vr_display/header_vr_display": "VR DISPLAY",
    "port/main_menu/training/header_training": "VR TUTORIAL",
    "port/main_menu/menu_coop": "CO-OP",
    "port/main_menu/menu_doubles": "PRO 2V2",
    "port/main_menu/menu_solo": "SOLO",
    "port/main_menu/menu_training": "VR TUTORIAL",
    "port/main_menu/menu_versus": "VERSUS",
    "shell/main_menu/menu_load_campaign": "CAMPAIGN",
    "shell/main_menu/menu_multiplayer": "MULTIPLAYER",
    "shell/main_menu/menu_settings": "SETTINGS",
    "shell/main_menu/menu_quit": "QUIT",
    "shell/main_menu/campaign_select/item_back": "BACK",
    "shell/main_menu/campaign_select/item_continue": "CONTINUE",
    "shell/main_menu/campaign_select/item_load_game": "LOAD GAME",
    "shell/main_menu/campaign_select/item_new_campaign": "NEW GAME",
    "shell/main_menu/campaign_select/header_load_game__0": "LOAD GAME",
    "shell/main_menu/difficulty_select/header_choose_difficulty__0": "CHOOSE DIFFICULTY",
    "shell/main_menu/gametype_select/header_select_gametype__0": "SELECT GAMETYPE",
    "shell/main_menu/multiplayer_type_select/direct_ip/header_direct_ip__0": "DIRECT IP",
    "shell/main_menu/multiplayer_type_select/header_multiplayer__0": "MULTIPLAYER",
    "shell/main_menu/multiplayer_type_select/join_game/filters/header_filters__0": "FILTERS",
    "shell/main_menu/multiplayer_type_select/join_game/header_internet__0": "INTERNET LOBBY",
    "shell/main_menu/multiplayer_type_select/join_game/header_lan__0": "LAN LOBBY",
    "shell/main_menu/multiplayer_type_select/mp_map_select/header_select_map__0": "SELECT MAP",
    "shell/main_menu/multiplayer_type_select/server_settings/header_server_settings__0": "SERVER SETUP",
    "shell/main_menu/player_profiles_select/header_select_profile__0": "SELECT PROFILE",
    "shell/main_menu/settings_select/multiplayer_setup/indicator_options_edit/header_indicator_options__0": "INDICATOR OPTIONS",
    "shell/main_menu/settings_select/multiplayer_setup/item_options_edit/header_item_options__0": "ITEM OPTIONS",
    "shell/main_menu/settings_select/multiplayer_setup/name_edit/header_gametype_name__0": "GAMETYPE NAME",
    "shell/main_menu/settings_select/multiplayer_setup/player_options_edit/header_player_options__0": "PLAYER OPTIONS",
    "shell/main_menu/settings_select/multiplayer_setup/playlist_edit/game_type_select/header_rules__0": "STEP 1: SELECT GAME",
    "shell/main_menu/settings_select/multiplayer_setup/playlist_edit/header_edit_multiplayer_gametype__0": "EDIT MULTIPLAYER GAMETYPE",
    "shell/main_menu/settings_select/multiplayer_setup/playlist_edit/header_set_options__0": "STEP 2: SET GAME RULES",
    "shell/main_menu/settings_select/multiplayer_setup/playlist_select/header_select_gametype_to_edit__0": "SELECT GAMETYPE TO EDIT",
    "shell/main_menu/settings_select/multiplayer_setup/teamplay_options_edit/header_teamplay_options__0": "TEAMPLAY OPTIONS",
    "shell/main_menu/settings_select/multiplayer_setup/vehicle_options_edit/header_vehicle_options__0": "VEHICLE OPTIONS",
    "shell/main_menu/settings_select/player_setup/player_profile_edit/audio_settings/header_profile_audio_settings__0": "AUDIO SETUP",
    "shell/main_menu/settings_select/player_setup/player_profile_edit/color_edit/header_profile_color__0": "MULTIPLAYER COLOR",
    "shell/main_menu/settings_select/player_setup/player_profile_edit/controller_edit/header_profile_controller_setting__0": "CONTROLLER SETUP",
    "shell/main_menu/settings_select/player_setup/player_profile_edit/controls_setup/header_profile_controls_settings__0": "CONTROLS SETUP",
    "shell/main_menu/settings_select/player_setup/player_profile_edit/header_edit_profile_settings__0": "EDIT PROFILE SETTINGS",
    "shell/main_menu/settings_select/player_setup/player_profile_edit/mouse_settings/header_profile_mouse_settings__0": "MOUSE SETUP",
    "shell/main_menu/settings_select/player_setup/player_profile_edit/name_edit/header_profile_name__0": "PROFILE NAME",
    "shell/main_menu/settings_select/player_setup/player_profile_edit/network_setup/header_profile_network_settings__0": "NETWORK SETUP",
    "shell/main_menu/settings_select/player_setup/player_profile_edit/video_settings/header_profile_video_settings__0": "VIDEO SETUP",
    "shell/main_menu/solo_level_select/header_load_level__0": "LOAD LEVEL",
}

# ---- el estilo (el de GOAT H1: tools/ce_menus.py, port_settings.title_backdrop)
ESCALA = 4
TITULO_IZQUIERDA, TITULO_ARRIBA, TITULO_ALTO = 30.68, 33.5, 21.5
TITULO_COLOR = (0x29, 0x95, 0xFD, 255)
PALABRA_ALTO, PALABRA_BASE, PALABRA_CENTRO, PALABRA_ESPACIO = 78, 102, 520, 1.0  # a escala 4, en 1024x256


def _fuente(alto_mayuscula):
    prueba = ImageFont.truetype(str(FUENTE), 1000, layout_engine=ImageFont.Layout.BASIC)
    izquierda, arriba, derecha, abajo = prueba.getbbox("H")
    return ImageFont.truetype(str(FUENTE), max(1, round(1000 * alto_mayuscula / (abajo - arriba))),
                              layout_engine=ImageFont.Layout.BASIC)


def _capa(fuente, texto, color, ancho, alto, borde=0):
    anchos = [fuente.getlength(c) for c in texto]
    x = PALABRA_CENTRO * ancho / 1024 - (sum(anchos) + PALABRA_ESPACIO * (len(texto) - 1)) / 2
    imagen = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    dibujo = ImageDraw.Draw(imagen)
    for c, a in zip(texto, anchos):
        dibujo.text((x, PALABRA_BASE * alto / 256), c, font=fuente, fill=color, anchor="ls",
                    stroke_width=borde, stroke_fill=color)
        x += a + PALABRA_ESPACIO
    return imagen


def palabra(texto, estado, ancho=1024, alto=256):
    """una palabra del menu: estado 0, sin elegir (azul tenue); 1, elegida (blanca con
    brillo azul). Si no cabe, mas pequena"""
    alto_letra = PALABRA_ALTO * alto / 256
    fuente = _fuente(alto_letra)
    largo = sum(fuente.getlength(c) for c in texto) + PALABRA_ESPACIO * (len(texto) - 1)
    if largo > ancho * 0.94:
        fuente = _fuente(alto_letra * ancho * 0.94 / largo)
    if estado == 0:
        return _capa(fuente, texto, (0x28, 0x95, 0xFF, round(0.467 * 255)), ancho, alto)
    brillo = _capa(fuente, texto, (0x28, 0x95, 0xFF, 255), ancho, alto, borde=11)
    brillo = brillo.filter(ImageFilter.GaussianBlur(2.19 * ESCALA))
    a = np.asarray(brillo).copy()
    a[..., 3] = (a[..., 3] * 0.65).astype(np.uint8)
    return Image.alpha_composite(Image.fromarray(a, "RGBA"), _capa(fuente, texto, (255, 255, 255, 255), ancho, alto))


def titulo(texto, ancho_logico=512, escala=ESCALA):
    """un titulo de pantalla: la placa oscura difuminada y las letras azules. Si no
    cabe, mas pequeno"""
    alto_letra = TITULO_ALTO
    fuente = _fuente(alto_letra * escala)
    disponible = (ancho_logico - TITULO_IZQUIERDA - 8) * escala
    if fuente.getlength(texto) > disponible:
        alto_letra = TITULO_ALTO * disponible / fuente.getlength(texto)
        fuente = _fuente(alto_letra * escala)
    largo = fuente.getlength(texto) / escala
    ancho, alto = ancho_logico * escala, 64 * escala
    alfa = np.zeros((alto, ancho), np.float32)
    x0, y0 = 29.08 * escala, 28.05 * escala
    alfa[round(y0):round(y0 + 40.95 * escala), round(x0):round(min(ancho, x0 + (largo + 28) * escala))] = 1
    alfa = gaussian_filter(alfa, sigma=(13.06 * escala, 14.23 * escala), mode="constant") * 0.893
    alfa[59 * escala:, :] = 0
    pixeles = np.zeros((alto, ancho, 4), np.uint8)
    pixeles[..., 0], pixeles[..., 1], pixeles[..., 2] = 0x02, 0x19, 0x31
    pixeles[..., 3] = np.clip(alfa * 255 + 0.5, 0, 255).astype(np.uint8)
    imagen = Image.fromarray(pixeles, "RGBA")
    arriba_mayuscula = fuente.getbbox("H")[1]
    # (mas pequeno: con la base en el mismo lugar)
    arriba = TITULO_ARRIBA + (TITULO_ALTO - alto_letra)
    ImageDraw.Draw(imagen).text((TITULO_IZQUIERDA * escala, arriba * escala - arriba_mayuscula), texto,
                                font=fuente, fill=TITULO_COLOR)
    return imagen


def informe_de_combate(ruta, texto, cap, izquierda, escala):
    """POSTGAME CARNAGE REPORT: borra las letras azules (las rellena con la placa de
    cada fila) y escribe el texto nuevo, del mismo color y alto, en el mismo lugar"""
    imagen = Image.open(ruta).convert("RGBA")
    a = np.asarray(imagen).astype(np.float32)
    r, g, b, alfa = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    letras = (b > 150) & (b > r + 60) & (alfa > 60)
    # (solo las letras de arriba: la linea celeste de abajo y el panel no)
    fila_linea = int(np.argmax(letras.sum(axis=1) > letras.shape[1] * 0.5)) if (letras.sum(axis=1) > letras.shape[1] * 0.5).any() else letras.shape[0]
    letras[fila_linea - 2:, :] = False
    ys, xs = np.where(letras)
    if len(ys) < 50:
        raise ValueError("no se encontraron las letras de " + str(ruta))
    color = tuple(int(v) for v in np.median(a[letras], axis=0))
    mascara = binary_dilation(letras, iterations=3 * escala // 2 + 1)
    arriba, abajo, izq, der = ys.min(), ys.max(), xs.min(), xs.max()
    for y in range(max(0, arriba - 6), min(a.shape[0], abajo + 7)):
        fila = mascara[y, izq - 10:der + 11]
        libres = a[y, izq - 10:der + 11][~fila]
        if len(libres):
            a[y, izq - 10:der + 11][fila] = np.median(libres, axis=0)
    limpia = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    fuente = _fuente(cap * escala)
    arriba_mayuscula = fuente.getbbox("H")[1]
    ImageDraw.Draw(limpia).text((izquierda * escala, arriba - arriba_mayuscula), texto, font=fuente,
                                fill=color[:3] + (max(color[3], 200),))
    return limpia


def dibujar():
    """dibuja todo en espanol; devuelve (cuantos, faltan): faltan son los dibujos con
    letras que no estan en las tablas (GOAT H1 agrego uno) o que ya no existen"""
    if not FUENTE.exists():
        raise FileNotFoundError(FUENTE)
    probar = ImageFont.truetype(str(FUENTE), 40)
    sin_letra = sorted({c for t in TEXTOS.values() for c in t if c != " " and probar.getmask(c).getbbox() is None})
    if sin_letra:
        raise ValueError("la fuente de los titulos no tiene: " + " ".join(sin_letra))
    faltan = []
    cuantos = 0
    # (port/assets/menus/ce)
    for ruta, ingles in CE_DIBUJOS.items():
        espanol = TEXTOS.get(ingles)
        if espanol is None:
            faltan.append(f"{ruta} ({ingles}): sin traduccion en TEXTOS")
            continue
        nombre = ruta.rsplit("/", 1)[1]
        if nombre.startswith(("menu_", "item_")):
            for estado in (0, 1):
                archivo = CE / f"{ruta}__{estado}.png"
                if not archivo.exists():
                    faltan.append(f"{archivo}: ya no existe")
                    continue
                palabra(espanol, estado, *Image.open(archivo).size).save(archivo, optimize=True)
                cuantos += 1
        else:
            archivo = CE / f"{ruta}.png"
            if not archivo.exists():
                faltan.append(f"{archivo}: ya no existe")
                continue
            ancho, alto = Image.open(archivo).size
            escala = alto // 64
            titulo(espanol, ancho // escala, escala).save(archivo, optimize=True)
            cuantos += 1
    # (los dibujos con letras de ce que no estan en la tabla: GOAT H1 agrego uno)
    conocidos = {str(CE / r) for r in CE_DIBUJOS}
    for archivo in sorted(list(CE.glob("port/**/*.png")) + list(CE.glob("shell/**/*.png"))):
        nombre = archivo.name
        # (los titulos de TRUCOS ya estan en espanol: trucos/header_*.png)
        if not nombre.startswith(("header_", "menu_", "item_")) or "/network_setup/cheats" in str(archivo) or "/parts/" in str(archivo):
            continue
        base = str(archivo)[:-4]
        sin_estado = base.rsplit("__", 1)[0] if "__" in archivo.stem else base
        if base not in conocidos and sin_estado not in conocidos:
            faltan.append(f"{archivo}: dibujo con letras nuevo, sin texto en CE_DIBUJOS")
    # (port/assets/titles: los que reemplazan los del ui.map)
    lista = json.loads((TITULOS / "titles.json").read_text(encoding="utf-8"))
    for dibujo in lista["assets"]:
        espanol = TEXTOS.get(dibujo["text"])
        archivo = TITULOS / f"{dibujo['name']}.png"
        if espanol is None:
            faltan.append(f"{archivo} ({dibujo['text']}): sin traduccion en TEXTOS")
            continue
        escala = dibujo["scale"]
        if dibujo["text"] == "POSTGAME CARNAGE REPORT":
            informe_de_combate(archivo, espanol, dibujo["cap"], dibujo["lefts"][0], escala).save(archivo, optimize=True)
        elif dibujo["height"] == 64 and dibujo["width"] == 256:
            palabra(espanol, dibujo["bitmap"] if "menu_" in dibujo["name"] else 0,
                    256 * escala, 64 * escala).save(archivo, optimize=True)
        else:
            titulo(espanol, dibujo["width"], escala).save(archivo, optimize=True)
        cuantos += 1
    return cuantos, faltan
