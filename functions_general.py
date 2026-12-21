import math
import os
import pickle
import random
import sys
import pygame
from pygame.locals import MOUSEWHEEL


def controls(game_state, game_settings, persons_database, planet_database, houses_database, ava, interface_mode, local_mode):
    pressed = pygame.key.get_pressed()
    control_click = pygame.mouse.get_pressed()[0]
    mouse_wheel = 0
    break_ = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif pressed[pygame.K_ESCAPE] and game_state['esc_timer'] == 0:
            game_state['esc_timer'] = 3
            if local_mode != '':
                local_mode = ''
            elif interface_mode != '':
                interface_mode = ''
        elif event.type == MOUSEWHEEL:
            mouse_wheel = event.y
        elif pressed[pygame.K_F5] and game_state['current_mode'] != 'main_menu':
            save_game_state(game_state, persons_database, planet_database, houses_database,  'savegame/quicksave.sav')
            game_state['error_text'] = 'Игра сохранена'
            game_state['error_counter'] = 240
        elif pressed[pygame.K_F8]:
            if os.path.isfile('savegame/quicksave.sav'):
                del persons_database
                del game_state
                del planet_database
                game_state, persons_database, planet_database, houses_database = load_game_state('savegame/quicksave.sav')
                game_state['error_text'] = 'Игра загружена'
                game_state['error_counter'] = 240
                ava = ''
                break_ = True
    return control_click, mouse_wheel, game_state, game_settings, persons_database, planet_database, houses_database, ava, break_, interface_mode, local_mode


def save_game_state(game_state, persons_database, planet_database, houses_database, file_name):
    game_save = [game_state, persons_database, planet_database, houses_database]
    try:
        with open(file_name, 'wb') as file:
            pickle.dump(game_save, file)
    except IOError:
        print("Error: Unable to save game state.")


def load_game_state(file_name):
    try:
        with open(file_name, 'rb') as file:
            game_save = pickle.load(file)
            game_state = game_save[0]
            persons_database = game_save[1]
            planet_database = game_save[2]
            houses_database = game_save[3]
            return game_state, persons_database, planet_database, houses_database
    except (IOError, pickle.UnpicklingError):
        print("Error: Unable to load game state.")


def read_ini(game_settings):
    try:
        with open('settings.ini', 'r', encoding='utf-8') as file:
            settings = (file.read())
            game_settings['scr_res_x'] = int(settings[(settings.find('resolution: ') + 12):16])
            cheats_track = settings.find('cheats_enabled: ')
            cheats = str(settings[cheats_track + 16:cheats_track + 20])
            if cheats == 'True':
                game_settings['cheats_enabled'] = True
            else:
                game_settings['cheats_enabled'] = False
            music_track = settings.find('music_volume: ')
            music_ = str(settings[music_track + 14:music_track + 16])
            if music_[1] == '/':
                music_ = music_[0]
            game_settings['music_vol'] = int(music_)
            sound_track = settings.find('sound_volume: ')
            sound_ = str(settings[sound_track + 14:sound_track + 16])
            if sound_[1] == '/':
                sound_ = sound_[0]
            game_settings['sound_vol'] = int(sound_)
    except FileNotFoundError:
        file = open('settings.ini', 'w')
        file.write('resolution: ')
        file.write(str(game_settings['scr_res_x']))
        file.write('\n')
        file.write('cheats_enabled: ')
        file.write(str(game_settings['cheats_enabled']))
        file.write('\n')
        file.write('music_volume: ')
        file.write(str(game_settings['music_vol']))
        file.write('\n')
        file.write('sound_volume: ')
        file.write(str(game_settings['sound_vol']))
        file.write('\n')
        file.close()
    return game_settings


def text_plate(surface, images, x, y, width, height, color='#E0CFB1', color_line='#9B764D', alpha=150, noise=0):
    plate = pygame.Surface((width, height))
    plate_header = pygame.Surface((width - 40, 10))
    plate_line = pygame.Surface((width - 40, 2))
    plate_noise = pygame.Surface((width - 10, 2))
    plate.fill(color)
    plate_header.fill(color)
    plate_line.fill(color_line)
    plate_noise.fill('black')
    plate.set_alpha(alpha)
    plate_noise.set_alpha(alpha - 50)
    surface.blit(plate, (x, y))
    for n in range(y + 5, y + height - 10, 6):
        surface.blit(plate_noise, (x + 5, n + noise))
    surface.blit(plate_header, (x + 20, y - 10))
    surface.blit(plate_line, (x + 20, y - 10))
    surface.blit(plate_line, (x + 20, y - 6))
    surface.blit(plate_line, (x + 20, y - 2))
    surface.blit(images['left_corner'], (x, y - 10))
    surface.blit(images['right_corner'], (x + width - 20, y - 10))
    return


def display_text(input_text, width, surface, text_font, font_size, x, y, color, centered=False, upper=0, strings=0):
    input_text_ = input_text.split(' ')
    result_text = ['']
    j = 0
    for i in range(len(input_text_)):
        if text_font.size(result_text[j] + input_text_[i])[0] > width or input_text_[i] == '@':
            j += 1
            if input_text_[i][-1:] == '@':
                input_text_[i] = input_text_[i][:-1]
            result_text.append(input_text_[i] + ' ')
        else:
            result_text[j] += input_text_[i] + ' '
    i = 0
    for t in result_text:
        if t[:1] == ' ':
            t = t[1:]
        # txt_surface = (text_font.render(t, True, 'black'), (0, 0))
        if centered:
            # rect = txt_surface.get_rect()
            # txt_shift = int(width - (rect.width/2))
            txt_shift = int((width - text_font.size(t)[0])/2)
        else:
            txt_shift = 0
        surface.blit(text_font.render(t, True, 'black'), (x + txt_shift, (y + i * font_size)))
        surface.blit(text_font.render(t, True, color), (x + txt_shift, (y + i * font_size)))
        i += 1
    return upper


def shifter(y, y_tgt, incr):
    if y_tgt > y:
        y += incr
        if y > y_tgt:
            y = y_tgt
    elif y_tgt < y:
        y -= incr
        if y < y_tgt:
            y = y_tgt
    return y


def create_button(button_text, mode, value, scr_mult, x, y, width, height, text_font, surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150):
    button = pygame.Surface((width, height))
    button_inside = pygame.Surface((width - 4, height - 4))
    button.set_alpha(alpha)
    button_inside.set_alpha(alpha)
    button_hbox = pygame.Rect(x / scr_mult, y / scr_mult, width / scr_mult, height / scr_mult)

    if control_click and button_hbox.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] is False:
        channel_1.play(sounds['click_sound'])
        if mode != value:
            mode = value
        else:
            mode = ''

    # Если режим кнопки не активен
    if mode != value:
        # Кнопка нажата
        if button_hbox.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            button.fill(color)
            button_inside.fill('grey')
            surface.blit(button, (x, y + 2))
            surface.blit(button_inside, (x + 2, y + 4))
            txt_shift = int((width - text_font.size(button_text)[0])/2)
            vert_shift = int((height - text_font.size(button_text)[1])/2)
            surface.blit(text_font.render(button_text, True, 'black'), (x + txt_shift, y + vert_shift + 2))
        # кнопка не нажата
        else:
            button.fill(color_line)
            button_inside.fill(color)
            surface.blit(button, (x, y))
            surface.blit(button_inside, (x + 2, y + 2))
            txt_shift = int((width - text_font.size(button_text)[0])/2)
            vert_shift = int((height - text_font.size(button_text)[1])/2)
            surface.blit(text_font.render(button_text, True, 'black'), (x + 1 + txt_shift, y + 1 + vert_shift))
            surface.blit(text_font.render(button_text, True, color_line), (x + txt_shift, y + vert_shift))
    # Если режим кнопки активен
    else:
        # Кнопка нажата
        if button_hbox.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            button.fill(color_line)
            button_inside.fill(color)
            surface.blit(button, (x, y))
            surface.blit(button_inside, (x + 2, y + 2))
            txt_shift = int((width - text_font.size(button_text)[0])/2)
            vert_shift = int((height - text_font.size(button_text)[1])/2)
            surface.blit(text_font.render(button_text, True, 'black'), (x + 1 + txt_shift, y + 1 + vert_shift))
            surface.blit(text_font.render(button_text, True, color_line), (x + txt_shift, y + vert_shift))
        # Кнопка не нажата
        else:
            button.fill(color)
            button_inside.fill('grey')
            surface.blit(button, (x, y + 2))
            surface.blit(button_inside, (x + 2, y + 4))
            txt_shift = int((width - text_font.size(button_text)[0])/2)
            vert_shift = int((height - text_font.size(button_text)[1])/2)
            surface.blit(text_font.render(button_text, True, 'black'), (x + txt_shift, y + vert_shift + 2))

    return mode


def signed_angle_deg(p1, p2, p3, p4):
    dx1, dy1 = p2[0] - p1[0], p2[1] - p1[1]
    dx2, dy2 = p4[0] - p3[0], p4[1] - p3[1]

    deg = math.degrees(math.atan2(dy2, dx2) - math.atan2(dy1, dx1))
    # Нормализуем в [-180, 180]
    deg = (deg + 180) % 360 - 90
    # if deg < 0:
    #     deg += 360
    return deg


