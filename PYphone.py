import pygame
import time
import sys

pygame.init()

# Nuove dimensioni: schermo alto 690 pixel
LARGHEZZA = 390
ALTEZZA = 690
schermo = pygame.display.set_mode((LARGHEZZA, ALTEZZA))
pygame.display.set_caption("Interfaccia iPhone - Modalità Password")
show_home_screen = False  # Variabile per gestire la visualizzazione della schermata home
phone_number = ""
call_options_mode = False
inserimento_nome_mode = False
nome_contatto = ""
current_screen = "login"  # oppure "home", se vuoi partire da lì
schermo_nero = False

# Colori
NERO = (0, 0, 0)
GRIGIO = (30, 30, 30)
BIANCO = (255, 255, 255)
VERDE = (0, 255, 0)       # Colore verde
ROSSO = (255, 0, 0)       # Colore rosso
BLU = (0, 0, 255)         # Colore blu
GIALLO = (255, 255, 0)    # Colore giallo
ARANCIONE = (255, 165, 0) # Colore arancione
VIOLA = (238, 130, 238)   # Colore viola
CELESTE = (135, 206, 250) 
BUTTON_BG = (50, 50, 50)
# Disegna le app principali come rettangoli colorati nella parte superiore
app_colors = [VERDE, ROSSO, BLU]
app_labels = ["Telefono", "SMS", "Foto"]
# Tile map della home: ogni riga contiene app o celle vuote ("")
tile_map = [
    ["Telefono", "Messaggi", "Foto", "Note"],
    ["Calendario", "Mappe", "Musica", "Mail"],
    ["", "", "", ""],  # Riga vuota (puoi aggiungere app più tardi)
    ["", "", "", ""],
    ["", "", "", ""],
]
# Font
font_orologio = pygame.font.SysFont("Arial", 80, bold=True)
font_data = pygame.font.SysFont("Arial", 30)
font_input = pygame.font.SysFont("Arial", 28)
font_button = pygame.font.SysFont("Arial", 32)
font_msg = pygame.font.SysFont("Arial", 24)

# Funzioni per orario e data
def ottieni_orario():
    return time.strftime("%H:%M")

def ottieni_data():
    return time.strftime("%A, %d %B %Y")

clock = pygame.time.Clock()

# Variabili per la barra inferiore (drag)
barra_collassata = ALTEZZA - 20        # In collasso, solo 20 pixel sono visibili (y = 670)
barra_aperta_altezza = ALTEZZA         # Quando aperta, la barra copre l'intero schermo (altezza 690)
barra_y = barra_collassata             # Posizione iniziale della parte superiore della barra
dragging = False
drag_start_y = 0
phone_number = ""
call_options_mode = False

# Soglia minima: se trascinata anche di 2 pixel, si apre completamente
min_drag = 2

# Variabili per la schermata password
password_screen_open = False
password_input = ""
access_granted = False
msg = ""  # Messaggio di feedback

# Variabili per la schermata di "Benvenuto"
show_welcome_screen = False
welcome_msg = "Accesso effettuato!\nBenvenuto nella tua home."

# Funzione per generare i pulsanti della tastiera numerica
def get_keypad_buttons(barra_y):
    keypad_start_y = barra_y + 60  
    margin = 20
    spacing = 10
    button_width = (LARGHEZZA - 2 * margin - 2 * spacing) // 3
    button_height = 60
    layout = [
        ["1", "2", "3"],
        ["4", "5", "6"],
        ["7", "8", "9"],
        ["clear", "0", "⌫"]
    ]
    buttons = []
    for row_index, row in enumerate(layout):
        for col_index, label in enumerate(row):
            x = margin + col_index * (button_width + spacing)
            y = keypad_start_y + row_index * (button_height + spacing)
            rect = pygame.Rect(x, y, button_width, button_height)
            buttons.append((label, rect))
    return buttons
def handle_tile_click(mouse_pos):
    # Imposta il numero di righe e colonne della tile map
    rows = len(tile_map)
    cols = len(tile_map[0])

    # Verifica se il clic del mouse è all'interno di uno dei tiles
    for row in range(rows):
        for col in range(cols):
            app_name = tile_map[row][col]
            # Supponiamo che le posizioni dei tiles siano calcolate come nel disegno della home screen
            x = 50 + col * 100  # esempio di posizione orizzontale
            y = 50 + row * 100  # esempio di posizione verticale

            # Se il clic è all'interno del tile
            if x <= mouse_pos[0] <= x + 80 and y <= mouse_pos[1] <= y + 80:
                print(f"App selezionata: {app_name}")
                # Puoi aggiungere qui la logica per "aprire" l'app selezionata

# Funzione per disegnare la home screen
def draw_home_screen(schermo, mouse_pos):
    # Fai il riempimento con sfondo nero
    schermo.fill(NERO)  # Sfondo nero per la home

    # Disegna la barra in basso come parte dello sfondo (prima di tutto)
    barra_app_altezza = 100
    pygame.draw.rect(schermo, GRIGIO, (0, ALTEZZA - barra_app_altezza, LARGHEZZA, barra_app_altezza))

    # Mappa delle applicazioni (tile map)
    app_map = [
        {'name': "Telefono", 'color': VERDE, 'x': 50, 'y': ALTEZZA // 2 - -245},
        {'name': "SMS", 'color': ROSSO, 'x': 150, 'y': ALTEZZA // 2 - -245},
        {'name': "Foto", 'color': BLU, 'x': 250, 'y': ALTEZZA // 2 - -245},  # Posizione delle app
        {'name': "Musica", 'color': GIALLO, 'x': 50, 'y': ALTEZZA // 2 - 300},
        {'name': "Calendario", 'color': ARANCIONE, 'x': 150, 'y': ALTEZZA // 2 - 300},
        {'name': "Google", 'color': CELESTE, 'x': 50, 'y': ALTEZZA // 2 - 150},
        {'name': "Gioco", 'color': VIOLA, 'x': 250, 'y': ALTEZZA // 2 - 300}
    ]

    # Disegna le app sopra la barra (appare sopra la barra, ma la barra è comunque visibile come sfondo)
    for app in app_map:
        x, y = app['x'], app['y']
        pygame.draw.rect(schermo, app['color'], pygame.Rect(x, y, 80, 80), border_radius=15)
        
        # Disegna il nome dell'app sotto il rettangolo
        app_text = font_msg.render(app['name'], True, BIANCO)
        app_text_rect = app_text.get_rect(center=(x + 40, y + 80 + 10))
        schermo.blit(app_text, app_text_rect)

        # Verifica se è stato cliccato sopra una tile
        if x <= mouse_pos[0] <= x + 80 and y <= mouse_pos[1] <= y + 80:
            pygame.draw.rect(schermo, BIANCO, pygame.Rect(x, y, 80, 80), border_radius=15, width=5)  # Evidenzia la selezione
            if pygame.mouse.get_pressed()[0]:  # Se il mouse è premuto
                print(f"App selezionata: {app['name']}")
                # Puoi aggiungere qui la logica per "aprire" l'app selezionata
                if app['name'] == "Telefono":
                    return "telefono"  # Cambia stato alla schermata del telefono
                elif app['name'] == "SMS":
                    return "sms"  # Puoi aggiungere altre app, come SMS, qui

    return "home"  # Se non è stato cliccato nulla, resta alla home
def login_screen():
    password = ""
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:  # Se premi invio, controlla la password
                    if password == "1234":
                        return True  # Password corretta, accedi alla home
                    else:
                        password = ""  # Reset della password se sbagliata
                elif evento.key == pygame.K_BACKSPACE:  # Cancella l'ultimo carattere
                    password = password[:-1]
                elif evento.key in range(48, 58):  # Numeri da 0 a 9
                    password += chr(evento.key)

        # Schermo di login
        schermo.fill(NERO)
        # Barra superiore grigia
        pygame.draw.rect(schermo, GRIGIO, (0, 0, LARGHEZZA, 150))  # Barra superiore con orologio
        # Disegna l'orologio nella barra
        orario = ottieni_orario()
        testo_orologio = font_orologio.render(orario, True, BIANCO)
        x_centro = (LARGHEZZA - testo_orologio.get_width()) // 2
        y_pos = 40  # posizione sotto la barra
        schermo.blit(testo_orologio, (x_centro, y_pos))
        # Disegna la password
        password_text = font_password.render("Password: " + password, True, BIANCO)
        schermo.blit(password_text, (LARGHEZZA // 2 - password_text.get_width() // 2, ALTEZZA // 2 - 30))
        pygame.display.flip()

def draw_telefono_screen(schermo, mouse_pos):
    global phone_number, call_options_mode, inserimento_nome_mode, nome_contatto, current_screen
    spacing = 10 
    schermo.fill(BIANCO)
    screen_width, screen_height = schermo.get_size()

    # Campo numero
    display_rect = pygame.Rect(20, 20, screen_width - 40, 50)
    pygame.draw.rect(schermo, GRIGIO, display_rect, border_radius=5)
    phone_text = font_msg.render(phone_number, True, BIANCO)
    schermo.blit(phone_text, (display_rect.x + 10, display_rect.y + 10))

    # Pulsante Home
    home_width, home_height = 60, 40
    home_x = (screen_width - home_width) // 2
    home_y = screen_height - home_height - 20
    home_rect = pygame.Rect(home_x, home_y, home_width, home_height)
    pygame.draw.rect(schermo, GRIGIO, home_rect, border_radius=10)
    home_text = font_msg.render("Home", True, BIANCO)
    schermo.blit(home_text, (home_x + 10, home_y + 10))
    if home_rect.collidepoint(mouse_pos) and pygame.mouse.get_pressed()[0]:
        current_screen = "home"

    # Tasto per numeri salvati
    saved_width, saved_height = 80, 40
    saved_x = (screen_width - saved_width) // 2
    saved_y = screen_height - saved_height - 70
    saved_rect = pygame.Rect(saved_x, saved_y, saved_width, saved_height)
    pygame.draw.rect(schermo, GRIGIO, saved_rect, border_radius=10)
    saved_text = font_msg.render("Salvati", True, BIANCO)
    schermo.blit(saved_text, (saved_x + 10, saved_y + 10))
    if saved_rect.collidepoint(mouse_pos) and pygame.mouse.get_pressed()[0]:
        current_screen = "numeri_salvati"

    # Se stai scrivendo un nome
    if inserimento_nome_mode:
        # Mostra campo per il nome
        name_rect = pygame.Rect(20, 90, screen_width - 40, 50)
        pygame.draw.rect(schermo, GRIGIO, name_rect, border_radius=5)
        name_text = font_msg.render(nome_contatto, True, BIANCO)
        schermo.blit(name_text, (name_rect.x + 10, name_rect.y + 10))

        # Tastiera (un terzo basso dello schermo)
        keys = [
            list("QWERTYUIOP"),
            list("ASDFGHJKL"),
            list("ZXCVBNM"),
            list("1234567890"),
        ]
        key_w, key_h = 50, 50
        spacing = 10
        start_y = screen_height * 2 // 3
        for r, row in enumerate(keys):
            row_width = len(row) * (key_w + spacing) - spacing
            start_x = (screen_width - row_width) // 2
            for c, char in enumerate(row):
                x = start_x + c * (key_w + spacing)
                y = start_y + r * (key_h + spacing)
                rect = pygame.Rect(x, y, key_w, key_h)
                pygame.draw.rect(schermo, GRIGIO, rect, border_radius=8)
                char_text = font_msg.render(char, True, BIANCO)
                schermo.blit(char_text, char_text.get_rect(center=rect.center))
                if rect.collidepoint(mouse_pos) and pygame.mouse.get_pressed()[0]:
                    nome_contatto += char

        # Tasto CANC
        canc_rect = pygame.Rect(30, screen_height - 110, 100, 40)
        pygame.draw.rect(schermo, ROSSO, canc_rect, border_radius=10)
        canc_text = font_msg.render("CANC", True, BIANCO)
        schermo.blit(canc_text, canc_text.get_rect(center=canc_rect.center))
        if canc_rect.collidepoint(mouse_pos) and pygame.mouse.get_pressed()[0]:
            nome_contatto = nome_contatto[:-1]

        # Tasto Conferma
        conferma_rect = pygame.Rect(screen_width - 130, screen_height - 110, 100, 40)
        pygame.draw.rect(schermo, VERDE, conferma_rect, border_radius=10)
        conf_text = font_msg.render("Conferma", True, BIANCO)
        schermo.blit(conf_text, conf_text.get_rect(center=conferma_rect.center))
        if conferma_rect.collidepoint(mouse_pos) and pygame.mouse.get_pressed()[0]:
            print(f"Contatto salvato: {nome_contatto} -> {phone_number}")
            nome_contatto = ""
            phone_number = ""
            call_options_mode = False
            inserimento_nome_mode = False

    elif not call_options_mode:
        # Tastierino numerico
        keypad = [
            ["1", "2", "3"],
            ["4", "5", "6"],
            ["7", "8", "9"],
            ["*", "0", "#"]
        ]
        tasto_w, tasto_h = 60, 60
        start_x = (screen_width - (3 * tasto_w + 2 * spacing)) // 2
        start_y = 100
        for r, row in enumerate(keypad):
            for c, val in enumerate(row):
                x = start_x + c * (tasto_w + spacing)
                y = start_y + r * (tasto_h + spacing)
                rect = pygame.Rect(x, y, tasto_w, tasto_h)
                pygame.draw.rect(schermo, GRIGIO, rect, border_radius=10)
                val_text = font_msg.render(val, True, BIANCO)
                schermo.blit(val_text, val_text.get_rect(center=rect.center))
                if rect.collidepoint(mouse_pos) and pygame.mouse.get_pressed()[0]:
                    phone_number += val

        # Tasto Chiama
        chiama_rect = pygame.Rect((screen_width - 120) // 2, start_y + 4 * (tasto_h + spacing), 120, 50)
        pygame.draw.rect(schermo, ARANCIONE, chiama_rect, border_radius=10)
        chiama_text = font_msg.render("Chiama", True, BIANCO)
        schermo.blit(chiama_text, chiama_text.get_rect(center=chiama_rect.center))
        if chiama_rect.collidepoint(mouse_pos) and pygame.mouse.get_pressed()[0]:
            call_options_mode = True

    else:
        # Opzioni chiamata: Salva e Chiama
        salva_rect = pygame.Rect((screen_width - 120) // 2 - 70, 400, 120, 50)
        chiama2_rect = pygame.Rect((screen_width - 120) // 2 + 70, 400, 120, 50)
        pygame.draw.rect(schermo, ARANCIONE, salva_rect, border_radius=10)
        pygame.draw.rect(schermo, ARANCIONE, chiama2_rect, border_radius=10)
        salva_text = font_msg.render("Salva", True, BIANCO)
        chiama2_text = font_msg.render("Chiama", True, BIANCO)
        schermo.blit(salva_text, salva_text.get_rect(center=salva_rect.center))
        schermo.blit(chiama2_text, chiama2_text.get_rect(center=chiama2_rect.center))
        if salva_rect.collidepoint(mouse_pos) and pygame.mouse.get_pressed()[0]:
            inserimento_nome_mode = True
        if chiama2_rect.collidepoint(mouse_pos) and pygame.mouse.get_pressed()[0]:
            print(f"Chiamata in corso al numero: {phone_number}")
            phone_number = ""
            call_options_mode = False

def draw_numeri_salvati_screen(schermo, mouse_pos):
    global current_screen
    # Disegna la schermata dei numeri salvati
    screen_width, screen_height = schermo.get_size()
    schermo.fill(BIANCO)

    # Aggiungi un tasto per tornare indietro
    pygame.draw.rect(schermo, GRIGIO, pygame.Rect(10, 10, 50, 50), border_radius=10)
    back_text = font_msg.render("Indietro", True, BIANCO)
    schermo.blit(back_text, (20, 25))

    # Disegna la lista dei numeri salvati
    start_y = 100
    for i, num in enumerate(numeri_salvati):
        num_text = font_msg.render(num, True, BIANCO)
        schermo.blit(num_text, (screen_width // 2 - num_text.get_width() // 2, start_y + i * 60))

    if pygame.mouse.get_pressed()[0]:
        # Se il tasto "Indietro" è stato premuto
        if pygame.Rect(10, 10, 50, 50).collidepoint(mouse_pos):
            current_screen = "telefono"


def draw_chiamata_screen(schermo, numero):
    # Schermata della chiamata
    schermo.fill(BIANCO)

    # Disegna informazioni sulla chiamata
    chiamata_text = font_msg.render(f"Chiamata a {numero}...", True, BIANCO)
    schermo.blit(chiamata_text, (50, 100))

    # Pulsante per terminare la chiamata
    pygame.draw.rect(schermo, GRIGIO, pygame.Rect(50, 200, 300, 50), border_radius=10)
    end_call_text = font_msg.render("Termina Chiamata", True, BIANCO)
    schermo.blit(end_call_text, (150, 215))

    # Gestisci il click per terminare la chiamata
    if 50 <= mouse_pos[0] <= 350 and 200 <= mouse_pos[1] <= 250:
        if pygame.mouse.get_pressed()[0]:  # Se il mouse è premuto
            return "telefono"  # Torna alla schermata del telefono

    return "chiamata"
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Gestione della schermata di login
        if current_screen == "login":
            if evento.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = evento.pos
                for label, rect in get_keypad_buttons(0):
                    if rect.collidepoint(mouse_pos):
                        if label == "clear":
                            password_input = ""
                        elif label == "⌫":
                            password_input = password_input[:-1]
                        else:
                            password_input += label
                        if len(password_input) == 4:
                            if password_input == "1234":
                                access_granted = True
                                msg = "Accesso consentito!"
                                current_screen = "home"  # Cambia stato a home
                            else:
                                msg = "Password errata!"
                            password_input = ""
                        break

            if not password_screen_open:
                if evento.type == pygame.MOUSEBUTTONDOWN:
                    mouse_x, mouse_y = evento.pos
                    if mouse_y >= barra_y:
                        dragging = True
                        drag_start_y = mouse_y
                elif evento.type == pygame.MOUSEBUTTONUP:
                    dragging = False
                    if barra_collassata - barra_y >= min_drag:
                        password_screen_open = True
                        barra_y = 0
                    else:
                        barra_y = barra_collassata
                elif evento.type == pygame.MOUSEMOTION and dragging:
                    mouse_x, mouse_y = evento.pos
                    delta = drag_start_y - mouse_y
                    nuova_pos = barra_collassata - delta
                    if nuova_pos > barra_collassata:
                        nuova_pos = barra_collassata
                    if nuova_pos < 0:
                        nuova_pos = 0
                    barra_y = nuova_pos

        # Gestione della schermata HOME
        elif current_screen == "home":
            mouse_pos = evento.pos
            ret_val = draw_home_screen(schermo, mouse_pos)  # Può restituire "telefono", "numeri_salvati", ecc.
            if ret_val != "home":
                current_screen = ret_val

        # Gestione degli eventi per il tasto che fa diventare lo schermo nero
        if current_screen != "telefono":
            if evento.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = evento.pos
                if schermo_nero == False:
                    schermo_nero = True  # Imposta il flag per far diventare lo schermo nero
                    telefono_aperto = True  # Segna che il telefono è stato cliccato
            if evento.type == pygame.MOUSEBUTTONUP:
                if telefono_aperto:
                    mouse_pos = evento.pos
                    if telefono_aperto and not pygame.Rect(100, 100, 50, 50).collidepoint(mouse_pos):
                        telefono_aperto = False  # Chiudi il telefono
                        schermo_nero = False  # Riporta lo schermo alla home (non nero)
                        current_screen = "home"  # Torna alla home

        # Gestione della schermata TELEFONO
        if current_screen == "telefono":
            mouse_pos = evento.pos
            ret_val = draw_telefono_screen(schermo, mouse_pos)
            if ret_val == "home":
                current_screen = "home"

    # Disegno dello schermo in base allo stato corrente
    if current_screen == "login":
        if schermo_nero:
            schermo.fill(NERO)
        else:
            schermo.fill(NERO)
        status_bar_altezza = 44
        pygame.draw.rect(schermo, GRIGIO, (0, 0, LARGHEZZA, status_bar_altezza))
        pygame.draw.circle(schermo, BIANCO, (30, status_bar_altezza // 2), 5)
        batteria_rect = pygame.Rect(LARGHEZZA - 50, 12, 30, 15)
        pygame.draw.rect(schermo, BIANCO, batteria_rect, 2)
        pygame.draw.rect(schermo, BIANCO, (LARGHEZZA - 15, 15, 5, 9))
        # Usa la funzione corretta "ottieni_orario"
        orario = ottieni_orario()
        testo_orologio = font_orologio.render(orario, True, BIANCO)
        orario_rect = testo_orologio.get_rect(center=(LARGHEZZA // 2, ALTEZZA // 3))
        schermo.blit(testo_orologio, orario_rect)
        data = ottieni_data()
        testo_data = font_data.render(data, True, BIANCO)
        data_rect = testo_data.get_rect(center=(LARGHEZZA // 2, ALTEZZA // 3 + 70))
        schermo.blit(testo_data, data_rect)
        if not password_screen_open:
            barra_altezza_corrente = ALTEZZA - barra_y
            pygame.draw.rect(schermo, GRIGIO, (0, barra_y, LARGHEZZA, barra_altezza_corrente))
            pygame.draw.rect(schermo, BIANCO, (LARGHEZZA // 2 - 40, barra_y + 5, 80, 5), border_radius=3)
        else:
            pygame.draw.rect(schermo, GRIGIO, (0, 0, LARGHEZZA, ALTEZZA))
            input_box = pygame.Rect(20, 10, LARGHEZZA - 40, 40)
            pygame.draw.rect(schermo, BIANCO, input_box, 2)
            input_text = font_input.render(password_input, True, BIANCO)
            schermo.blit(input_text, (input_box.x + 10, input_box.y + 10))
            for label, rect in get_keypad_buttons(barra_y):
                pygame.draw.rect(schermo, BUTTON_BG, rect, border_radius=10)
                pygame.draw.rect(schermo, BIANCO, rect, 3, border_radius=10)
                button_text = font_button.render(label, True, BIANCO)
                button_text_rect = button_text.get_rect(center=rect.center)
                schermo.blit(button_text, button_text_rect)
        if msg:
            msg_text = font_msg.render(msg, True, ROSSO if "errato" in msg else VERDE)
            schermo.blit(msg_text, (20, ALTEZZA - 90))
    elif current_screen == "telefono":
        # La funzione draw_telefono_screen si occupa del disegno
        pass

    pygame.display.flip()
    clock.tick(60)
