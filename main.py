import ctypes
import os
import random
import sys

import pygame

from functions_interface import interface_display
from functions_general import controls, display_text, text_plate, shifter, create_button, load_game_state
from functions_generators import person_generator, person_data, person_ava
from general_interface import general_interface
from genes_database import genes_database
from new_game import new_game
from persons_database import persons_database
from planet_database import planet_database

# Инициализация загружаемых настроек
user32 = ctypes.windll.user32
user32.SetProcessDPIAware()
scr_res_x = 1920

pygame.init()
screen = pygame.display.set_mode((1920, 1080))
surface = pygame.Surface((1920, 1080))
clock = pygame.time.Clock()

fonts = {
    'text_30': pygame.font.Font('fonts/HIbiny Light.ttf', 30),
    'text_20': pygame.font.Font('fonts/HIbiny Light.ttf', 20),
}

images = {
    'left_corner': pygame.image.load("images/ui/left_corner.png").convert_alpha(),
    'right_corner': pygame.image.load("images/ui/right_corner.png").convert_alpha(),
    'map_marker': pygame.image.load("images/ui/map_marker.png").convert_alpha(),
    'window_1': pygame.image.load("images/bg/window_1.png").convert_alpha(),
    'planet_green_bg': pygame.image.load("images/bg/planet_green_bg.png").convert_alpha(),
    'planet_desert_bg': pygame.image.load("images/bg/planet_desert_bg.png").convert_alpha(),
    'planet_green': pygame.image.load("images/bg/planet_green.png").convert_alpha(),
    'planet_desert': pygame.image.load("images/bg/planet_desert.png").convert_alpha(),
    'planet_ice': pygame.image.load("images/bg/planet_ice.png").convert_alpha(),
}

game_state = {
    'current_version': 'v.0.0.1',
    'current_mode': 'main_menu',
    'current_planet': 'Иден',
    'money': 1000,
    'current_turn': 0,
    'teachers': [],
    'students': [],
    'agents': [],
    'error_text': '',
    'error_counter': 0,
}

# Инициализация
alpha = 200
counter = 0
noise = 0
ava = ''

while True:

    clock.tick(60)
    fps = int(clock.get_fps())
    control_click, mouse_wheel, persons_database, game_state, planet_database, ava, break_ = controls(persons_database, game_state, planet_database, ava)
    counter += 1
    if counter > 60:
        counter = 0
    if game_state['error_counter'] > 0:
        game_state['error_counter'] -= 1
    else:
        game_state['error_text'] = ''
    noise = int(counter/10)

    # Фон
    surface.fill('black')

    # # Графическое окно
    text_plate(surface, images, 300, 150, 700, 800, '#03193F', '#8ED7FF', alpha, noise)
    display_text(game_state['current_version'], 600, surface, fonts['text_20'], 20, 350, 180, 'white')

    # Кнопка
    game_state['current_mode'] = create_button('Новая игра', game_state['current_mode'], 'new_game', 1300, 350, 420, 40, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)
    game_state['current_mode'] = create_button('Продолжить', game_state['current_mode'], 'quick_load', 1300, 395, 420, 40, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)
    game_state['current_mode'] = create_button('Загрузить', game_state['current_mode'], 'save_load', 1300, 440, 420, 40, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)
    game_state['current_mode'] = create_button('Справка', game_state['current_mode'], 'help', 1300, 485, 420, 40, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)
    game_state['current_mode'] = create_button('Выход', game_state['current_mode'], 'quit', 1300, 530, 420, 40, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)

    # Действия
    if game_state['current_mode'] == 'new_game':
        persons_database, game_state, planet_database = new_game(persons_database, game_state, planet_database)
    elif game_state['current_mode'] == 'general_interface':
        persons_database, game_state, planet_database = general_interface(surface, screen, game_state, images, fonts, persons_database, planet_database)
    elif game_state['current_mode'] == 'quick_load':
        if os.path.isfile('savegame/quicksave.sav'):
            del persons_database
            del game_state
            del planet_database
            persons_database, game_state, planet_database = load_game_state('savegame/quicksave.sav')
            game_state['error_text'] = 'Игра загружена'
            game_state['error_counter'] = 240
            ava = ''
        else:
            game_state['current_mode'] = ''
    elif game_state['current_mode'] == 'save_load':
        game_state['error_text'] = 'Функция не реализована'
        game_state['error_counter'] = 240
        game_state['current_mode'] = ''
    elif game_state['current_mode'] == 'help':
        game_state['error_text'] = 'Функция не реализована'
        game_state['error_counter'] = 240
        game_state['current_mode'] = ''
    elif game_state['current_mode'] == 'quit':
        pygame.quit()
        sys.exit()

    # Сообщение об ошибке
    if game_state['error_text'] != '':
        text_plate(surface, images, 760, 480, 400, 62, '#992300', '#8ED7FF', alpha, noise)
        display_text(game_state['error_text'], 400, surface, fonts['text_20'], 20, 780, 500, 'white')

    surface.blit(fonts['text_20'].render('FPS:' + str(fps), True, 'white'), (10, 1050))
    screen.blit(surface, (0, 0))
    pygame.display.flip()