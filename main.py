import ctypes
import os
import random
import sys

import pygame

from functions_interface import interface_display, settings_interface, saveload_screen
from functions_general import controls, display_text, text_plate, shifter, create_button, load_game_state, read_ini
from functions_generators import person_generator, person_data, person_ava
from general_interface import general_interface
from genes_database import genes_database
from new_game import new_game
from persons_database import persons_database
from planet_database import planet_database
from houses_database import houses_database

# Инициализация загружаемых настроек
user32 = ctypes.windll.user32
user32.SetProcessDPIAware()
scr_res_x = user32.GetSystemMetrics(0)
if scr_res_x == 1920:
    scr_mult = 1
elif scr_res_x == 1600:
    scr_mult = 1.2
else:
    scr_mult = 1.5

game_settings = {
    'scr_res_x': scr_res_x,
    'scr_mult': scr_mult,
    'cheats_enabled': False,
    'music_vol': 10,
    'sound_vol': 10,
}

# Получаем настройки из файла
game_settings = read_ini(game_settings)
if game_settings['scr_res_x'] == 1920:
    game_settings['scr_mult'] = 1
elif game_settings['scr_res_x'] == 1600:
    game_settings['scr_mult'] = 1.2
else:
    game_settings['scr_mult'] = 1.5
scr_mult = game_settings['scr_mult']

pygame.init()
screen = pygame.display.set_mode((1920 / game_settings['scr_mult'], 1080 / game_settings['scr_mult']))
surface = pygame.Surface((1920, 1080))
pygame.display.set_caption("The School")
clock = pygame.time.Clock()

fonts = {
    'text_30': pygame.font.Font('fonts/HIbiny Light.ttf', 30),
    'text_20': pygame.font.Font('fonts/HIbiny Light.ttf', 20),
}

images = {
    'left_corner': pygame.image.load("images/ui/left_corner.png").convert_alpha(),
    'right_corner': pygame.image.load("images/ui/right_corner.png").convert_alpha(),
    'map_marker': pygame.image.load("images/ui/map_marker.png").convert_alpha(),
    'left_flier': pygame.image.load("images/ui/left_flier.png").convert_alpha(),
    'left_flier_light': pygame.image.load("images/ui/left_flier_light.png").convert_alpha(),
    'right_flier': pygame.image.load("images/ui/right_flier.png").convert_alpha(),
    'right_flier_light': pygame.image.load("images/ui/right_flier_light.png").convert_alpha(),
    'planet_shade': pygame.image.load("images/ui/planet_shade.png").convert_alpha(),
    'planet_shade2': pygame.image.load("images/ui/planet_shade2.png").convert_alpha(),
    'planet_shade3': pygame.image.load("images/ui/planet_shade3.png").convert_alpha(),
    'planet_shade4': pygame.image.load("images/ui/planet_shade4.png").convert_alpha(),
    'window_1': pygame.image.load("images/bg/window_1.png").convert_alpha(),
    'Иден': pygame.image.load("images/bg/planet_green_bg.png").convert_alpha(),
    'Саламанка': pygame.image.load("images/bg/planet_desert_bg.png").convert_alpha(),
    'Гадес II': pygame.image.load("images/bg/planet_ice_bg.png").convert_alpha(),
    'Капри VI': pygame.image.load("images/bg/planet_industrial_bg.png").convert_alpha(),
    'Хараппа': pygame.image.load("images/bg/planet_jungle_bg.png").convert_alpha(),
    'Иштар III': pygame.image.load("images/bg/planet_acid_bg.png").convert_alpha(),
    'Колыбель': pygame.image.load("images/bg/planet_primordial_bg.png").convert_alpha(),
    'Огун V': pygame.image.load("images/bg/planet_volcano_bg.png").convert_alpha(),
    'Кронос I': pygame.image.load("images/bg/planet_gas_bg.png").convert_alpha(),
}

sounds = {
    'click_sound': pygame.mixer.Sound('sounds/click.mp3'),
}

game_state = {
    'current_version': 'v.0.0.3 21.12.2026',
    'keep_music': True,
    'esc_timer': 0,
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

start_planet = (
    'Иден',
    'Саламанка',
    'Гадес II',
    'Капри VI',
    'Хараппа',
    'Иштар III',
    'Колыбель',
    'Огун V',
    'Кронос I'
)
chance = random.randint(0, len(start_planet) - 1)
game_state['current_planet'] = start_planet[chance]

# Инициализация
alpha = 200
counter = 0
noise = 0
ava = ''
action = ''
interface_mode, local_mode = '', ''
files_located = []
sorted_files = {}

left_fliers = {
    1: [random.randint(0, 1920), random.randint(400, 530), random.randint(0, 60), 0, random.uniform(0.66, 0.85)],
    2: [random.randint(0, 1920), random.randint(400, 530), random.randint(0, 60), 0, random.uniform(0.66, 0.85)],
    3: [random.randint(0, 1920), random.randint(400, 530), random.randint(0, 60), 0, random.uniform(0.66, 0.85)],
    4: [random.randint(0, 1920), random.randint(400, 530), random.randint(0, 60), 0, random.uniform(0.66, 0.85)],
    5: [random.randint(0, 1920), random.randint(400, 530), random.randint(0, 60), 0, random.uniform(0.66, 0.85)],
}
right_fliers = {
    1: [random.randint(0, 1920), random.randint(400, 530), random.randint(0, 60), 0, random.uniform(0.85, 1.25)],
    2: [random.randint(0, 1920), random.randint(400, 530), random.randint(0, 60), 0, random.uniform(0.85, 1.25)],
    3: [random.randint(0, 1920), random.randint(400, 530), random.randint(0, 60), 0, random.uniform(0.85, 1.25)],
    4: [random.randint(0, 1920), random.randint(400, 530), random.randint(0, 60), 0, random.uniform(0.85, 1.25)],
    5: [random.randint(0, 1920), random.randint(400, 530), random.randint(0, 60), 0, random.uniform(0.85, 1.25)],
}

# Звук
# pygame.mixer.music.load('sounds/test_music.mp3')
# pygame.mixer.music.play(-1)
music_ = float(game_settings['music_vol'] / 10)
pygame.mixer.music.set_volume(music_)
channel_1 = pygame.mixer.Channel(1)  # Канал для звуков интерфейса
sound_ = float(game_settings['sound_vol'] / 10)
channel_1.set_volume(sound_)

while True:

    clock.tick(60)
    fps = int(clock.get_fps())
    control_click, mouse_wheel, game_state, game_settings, persons_database, planet_database, houses_database, ava, break_, interface_mode, local_mode = controls(game_state, game_settings, persons_database, planet_database, houses_database, ava, interface_mode, local_mode)
    counter += 1
    if counter > 60:
        counter = 0
    if game_state['esc_timer'] > 0:
        game_state['esc_timer'] -= 1
    if game_state['error_counter'] > 0:
        game_state['error_counter'] -= 1
    else:
        game_state['error_text'] = ''
    noise = int(counter / 10)
    if game_state['current_mode'] != 'save_load':
        files_located, sorted_files = [], {}

    # Фон
    surface.blit(images[game_state['current_planet']], (0, 0))

    # Флаеры
    for lf in left_fliers:
        if left_fliers[lf][3] > 0:
            left_fliers[lf][3] -= 1
        else:
            if left_fliers[lf][0] > - 20:
                surface.blit(images['left_flier'], (left_fliers[lf][0], left_fliers[lf][1]))
                left_fliers[lf][2] += 1
                if left_fliers[lf][2] >= 60:
                    left_fliers[lf][2] = 0
                if left_fliers[lf][2] > 20:
                    surface.blit(images['left_flier_light'], (int(left_fliers[lf][0]), left_fliers[lf][1]))
                left_fliers[lf][0] -= left_fliers[lf][4]
            else:
                left_fliers[lf][3] = random.randint(0, 120)
                left_fliers[lf][0] = 1920
    for rf in right_fliers:
        if right_fliers[rf][3] > 0:
            right_fliers[rf][3] -= 1
        else:
            if right_fliers[rf][0] < 1920:
                surface.blit(images['right_flier'], (right_fliers[rf][0], right_fliers[rf][1]))
                right_fliers[rf][2] += 1
                if right_fliers[rf][2] >= 60:
                    right_fliers[rf][2] = 0
                if right_fliers[rf][2] > 20:
                    surface.blit(images['right_flier_light'], (int(right_fliers[rf][0]), right_fliers[rf][1]))
                right_fliers[rf][0] += right_fliers[rf][4]
            else:
                right_fliers[rf][3] = random.randint(0, 120)
                right_fliers[rf][0] = - 25

    # Окно выбора планеты
    text_plate(surface, images, 1480, 20, 320, 50, '#03193F', '#8ED7FF', alpha, noise)
    display_text('Планета ' + game_state['current_planet'], 400, surface, fonts['text_30'], 230, 1552, 32, 'black')
    display_text('Планета ' + game_state['current_planet'], 400, surface, fonts['text_30'], 230, 1550, 30, 'white')

    # Кнопка
    action = create_button('Сменить планету', action, 'new_planet', game_settings['scr_mult'], 1480, 75, 320, 40, fonts['text_30'], surface, control_click, sounds, channel_1, color='#808080', color_line='#8ED7FF', alpha=150)
    game_state['current_mode'] = create_button('Новая игра', game_state['current_mode'], 'new_game', game_settings['scr_mult'], 1300, 350, 420, 40, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)
    game_state['current_mode'] = create_button('Продолжить', game_state['current_mode'], 'quick_load', game_settings['scr_mult'], 1300, 395, 420, 40, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)
    action = create_button('Загрузить', action, 'save_load', game_settings['scr_mult'], 1300, 440, 420, 40, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)
    interface_mode = create_button('Настройки', interface_mode, 'setting', game_settings['scr_mult'], 1300, 485, 420, 40, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)
    action = create_button('Справка', action, 'help', game_settings['scr_mult'], 1300, 530, 420, 40, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)
    game_state['current_mode'] = create_button('Выход', game_state['current_mode'], 'quit', game_settings['scr_mult'], 1300, 575, 420, 40, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)

    if action == 'save_load':
        if game_state['current_mode'] == 'save_load':
            action = ''
            interface_mode = ''
            game_state['current_mode'] = 'main_menu'
        else:
            action = ''
            interface_mode = ''
            game_state['current_mode'] = 'save_load'
    elif action == 'help':
        if game_state['current_mode'] == 'help':
            action = ''
            interface_mode = ''
            game_state['current_mode'] = 'main_menu'
        else:
            action = ''
            interface_mode = ''
            game_state['current_mode'] = 'help'

    # Действия
    if game_state['current_mode'] == 'new_game':
        game_state, game_settings, persons_database, planet_database, houses_database = new_game(game_state, game_settings, persons_database, planet_database, houses_database)
    elif game_state['current_mode'] == 'general_interface':
        game_state, game_settings, screen, persons_database, planet_database, houses_database = general_interface(surface, screen, game_state, game_settings, images, fonts, sounds, channel_1, persons_database, planet_database, houses_database)
    elif game_state['current_mode'] == 'quick_load':
        if os.path.isfile('savegame/quicksave.sav'):
            del persons_database
            del game_state
            del planet_database
            game_state, persons_database, planet_database, houses_database = load_game_state('savegame/quicksave.sav')
            game_state['error_text'] = 'Игра загружена'
            game_state['error_counter'] = 240
            ava = ''
        else:
            game_state['current_mode'] = ''
    elif game_state['current_mode'] == 'save_load':
        game_settings, game_state, break_, interface_mode, files_located, sorted_files, persons_database, planet_database, houses_database = saveload_screen(surface, game_settings, game_state, True, sounds, images, fonts, channel_1, control_click, noise, break_, interface_mode, files_located, sorted_files, persons_database, planet_database, houses_database)
    elif game_state['current_mode'] == 'help':
        text_plate(surface, images, 300, 150, 700, 800, '#03193F', '#8ED7FF', alpha, noise)
        display_text(game_state['current_version'], 600, surface, fonts['text_20'], 20, 350, 180, 'white')
        display_text('Планета ' + game_state['current_planet'], 600, surface, fonts['text_20'], 20, 350, 240, 'white')
        display_text(planet_database[game_state['current_planet']]['descr'], 600, surface, fonts['text_20'], 20, 350, 280, 'white')
    elif game_state['current_mode'] == 'quit':
        pygame.quit()
        sys.exit()

    if interface_mode == 'setting':
        game_state['current_mode'] = ''
        game_settings, game_state, break_, interface_mode = settings_interface(surface, game_settings, game_state, True, sounds, images, fonts, channel_1, control_click, noise, break_, interface_mode)
        if break_:
            pygame.display.quit()
            pygame.init()
            screen = pygame.display.set_mode((1920 / game_settings['scr_mult'], 1080 / game_settings['scr_mult']))
            surface = pygame.Surface((1920, 1080))
            pygame.display.set_caption("The School")
            break_ = False

    if action == 'new_planet':
        old_chance = chance
        chance += 1
        if chance == len(start_planet):
            chance = 0
        game_state['current_planet'] = start_planet[chance]
        action = ''
        # if game_state['current_mode'] != 'help':
        #     game_state['current_mode'] = ''

    # Сообщение об ошибке
    if game_state['error_text'] != '':
        if game_state['error_text'][:4] == 'Игра':
            color = 'black'
        else:
            color = '#992300'
        text_plate(surface, images, 760, 480, 400, 62, color, '#8ED7FF', alpha, noise)
        display_text(game_state['error_text'], 400, surface, fonts['text_20'], 20, 780, 500, 'white')

    surface.blit(fonts['text_20'].render('FPS:' + str(fps), True, 'white'), (10, 1050))

    surface_res = pygame.Surface((1920 / game_settings['scr_mult'], 1080 / game_settings['scr_mult']))
    pygame.transform.smoothscale(surface, (1920 / game_settings['scr_mult'], 1080 / game_settings['scr_mult']), dest_surface=surface_res)
    screen.blit(surface_res, (0, 0))
    pygame.display.flip()
