import math
import os
import pickle
import sys

import pygame

from functions_general import text_plate, display_text, create_button, read_ini, save_game_state, load_game_state
from knowledge_database import knowledge_database, knowledge_caste_allowance
from datetime import datetime


def settings_interface(surface, game_settings, game_state, main_menu, sounds, images, fonts, channel_1, control_click, noise, break_, interface_mode):

    action_mode = ''
    res = game_settings['scr_res_x']

    text_plate(surface, images, 630, 100, 660, 800, '#03193F', '#8ED7FF', 150, noise)
    display_text('Меню настроек', 660, surface, fonts['text_30'], 30, 630, 150, 'white', True)
    game_settings['cheats_enabled'] = checkpoint(surface, game_settings['cheats_enabled'], 720, 250, 'white', game_settings['scr_mult'], control_click, sounds, channel_1)
    display_text('Включить читы', 120, surface, fonts['text_20'], 20, 760, 250, 'white')

    res = create_button('1920x1080', res, 1920, game_settings['scr_mult'], 800, 300, 320, 40, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='white', alpha=150)
    res = create_button('1600x900', res, 1600, game_settings['scr_mult'], 800, 345, 320, 40, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='white', alpha=150)
    res = create_button('1280x720', res, 1280, game_settings['scr_mult'], 800, 390, 320, 40, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='white', alpha=150)

    display_text('Громкость музыки:', 220, surface, fonts['text_20'], 20, 750, 480, 'white')
    action_mode = create_button('X', action_mode, 'music_off', game_settings['scr_mult'], 920, 480, 20, 20, fonts['text_20'], surface, control_click, sounds, channel_1, color='#03193F', color_line='red', alpha=150)
    action_mode = create_button('-', action_mode, 'music_minus', game_settings['scr_mult'], 940, 480, 20, 20, fonts['text_20'], surface, control_click, sounds, channel_1, color='#03193F', color_line='white', alpha=150)
    action_mode = create_button('+', action_mode, 'music_plus', game_settings['scr_mult'], 1160, 480, 20, 20, fonts['text_20'], surface, control_click, sounds, channel_1, color='#03193F', color_line='white', alpha=150)
    for i in range(1, 11):
        action_mode = create_button('', action_mode, 'music_' + str(i), game_settings['scr_mult'], 940 + (i * 20), 480, 20, 20, fonts['text_20'], surface, control_click, sounds, channel_1, color='#03193F', color_line='white', alpha=150)
        if game_settings['music_vol'] >= i:
            box2_surface = pygame.Surface((18, 18))
            box2_surface.fill('white')
            surface.blit(box2_surface, (942 + (i * 20), 482))
    display_text('Громкость звука:', 220, surface, fonts['text_20'], 20, 750, 540, 'white')
    action_mode = create_button('X', action_mode, 'sound_off', game_settings['scr_mult'], 920, 540, 20, 20, fonts['text_20'], surface, control_click, sounds, channel_1, color='#03193F', color_line='red', alpha=150)
    action_mode = create_button('-', action_mode, 'sound_minus', game_settings['scr_mult'], 940, 540, 20, 20, fonts['text_20'], surface, control_click, sounds, channel_1, color='#03193F', color_line='white', alpha=150)
    action_mode = create_button('+', action_mode, 'sound_plus', game_settings['scr_mult'], 1160, 540, 20, 20, fonts['text_20'], surface, control_click, sounds, channel_1, color='#03193F', color_line='white', alpha=150)
    for i in range(1, 11):
        action_mode = create_button('', action_mode, 'sound_' + str(i), game_settings['scr_mult'], 940 + (i * 20), 540, 20, 20, fonts['text_20'], surface, control_click, sounds, channel_1, color='#03193F', color_line='white', alpha=150)
        if game_settings['sound_vol'] >= i:
            box2_surface = pygame.Surface((18, 18))
            box2_surface.fill('white')
            surface.blit(box2_surface, (942 + (i * 20), 542))
    if not main_menu:
        action_mode = create_button('Загрузка / Сохранение', action_mode, 'save_load', game_settings['scr_mult'], 800, 735, 320, 40, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='white', alpha=150)
    action_mode = create_button('Выйти в Главное меню', action_mode, 'main_menu', game_settings['scr_mult'], 800, 780, 320, 40, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='white', alpha=150)
    action_mode = create_button('Выйти на рабочий стол', action_mode, 'quit', game_settings['scr_mult'], 800, 825, 320, 40, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='white', alpha=150)

    if action_mode == 'music_off':
        if game_settings['music_vol'] > 0:
            game_settings['music_vol'] = 0
        else:
            game_settings['music_vol'] = 10
        pygame.mixer.music.set_volume(float(game_settings['music_vol'] / 10))
        os.remove('settings.ini')
        read_ini(game_settings)
    elif action_mode == 'music_minus':
        if game_settings['music_vol'] > 0:
            game_settings['music_vol'] -= 1
        pygame.mixer.music.set_volume(float(game_settings['music_vol'] / 10))
        os.remove('settings.ini')
        read_ini(game_settings)
    elif action_mode == 'music_plus':
        if game_settings['music_vol'] < 10:
            game_settings['music_vol'] += 1
        pygame.mixer.music.set_volume(float(game_settings['music_vol'] / 10))
        os.remove('settings.ini')
        read_ini(game_settings)
    elif action_mode[:6] == 'music_':
        game_settings['music_vol'] = int(action_mode[6:])
        pygame.mixer.music.set_volume(float(game_settings['music_vol'] / 10))
        os.remove('settings.ini')
        read_ini(game_settings)
    elif action_mode == 'sound_off':
        if game_settings['sound_vol'] > 0:
            game_settings['sound_vol'] = 0
        else:
            game_settings['sound_vol'] = 10
        channel_1.set_volume(float(game_settings['sound_vol'] / 10))
        os.remove('settings.ini')
        read_ini(game_settings)
    elif action_mode == 'sound_minus':
        if game_settings['sound_vol'] > 0:
            game_settings['sound_vol'] -= 1
        channel_1.set_volume(float(game_settings['sound_vol'] / 10))
        os.remove('settings.ini')
        read_ini(game_settings)
    elif action_mode == 'sound_plus':
        if game_settings['sound_vol'] < 10:
            game_settings['sound_vol'] += 1
        channel_1.set_volume(float(game_settings['sound_vol'] / 10))
        os.remove('settings.ini')
        read_ini(game_settings)
    elif action_mode[:6] == 'sound_':
        game_settings['sound_vol'] = int(action_mode[6:])
        channel_1.set_volume(float(game_settings['sound_vol'] / 10))
        os.remove('settings.ini')
        read_ini(game_settings)
    elif res == 1920 and game_settings['scr_res_x'] != 1920:
        game_settings['scr_res_x'] = 1920
        game_settings['scr_mult'] = 1
        os.remove('settings.ini')
        read_ini(game_settings)
        break_ = True
    elif res == 1600 and game_settings['scr_res_x'] != 1600:
        game_settings['scr_res_x'] = 1600
        game_settings['scr_mult'] = 1.2
        os.remove('settings.ini')
        read_ini(game_settings)
        break_ = True
    elif res == 1280 and game_settings['scr_res_x'] != 1280:
        game_settings['scr_res_x'] = 1280
        game_settings['scr_mult'] = 1.5
        os.remove('settings.ini')
        read_ini(game_settings)
        break_ = True
    elif action_mode == 'main_menu':
        if not main_menu:
            break_ = True
            game_state['current_mode'] = 'main_menu'
        else:
            interface_mode = ''
    elif action_mode == 'save_load':
        interface_mode = 'save_load'
    elif action_mode == 'quit':
        pygame.quit()
        sys.exit()

    return game_settings, game_state, break_, interface_mode


def saveload_screen(surface, game_settings, game_state, main_menu, sounds, images, fonts, channel_1, control_click, noise, break_, interface_mode, files_located, sorted_files, persons_database, planet_database, houses_database):

    if files_located == []:
        try:
            files_located = os.listdir('savegame/')
        except FileNotFoundError:
            os.makedirs('savegame', exist_ok=True)
        sorted_files = {}
        for file_name in files_located:
            if file_name[-4:] == '.sav':
                # ,'имя директора', 'версия', 'дата + время', прочитан ли правильно
                sorted_files[file_name] = ['Директор', '', '', True]
                timestamp = os.path.getmtime('savegame/' + file_name)
                time_text = datetime.fromtimestamp(timestamp).strftime('%d.%m.%Y %H:%M:%S')
                sorted_files[file_name][2] = time_text
        for file_name in sorted_files.keys():
            try:
                with open('savegame/' + file_name, 'rb') as file:
                    game_save = pickle.load(file)
                    game_state_ = game_save[0]
                    game_state['keep_music'] = False
                    sorted_files[file_name][0] = 'Директор'
                    sorted_files[file_name][1] = game_state_['current_version']
                    del game_state_
            except (IOError, pickle.UnpicklingError):
                sorted_files[file_name][0] = '-- ОШИБКА ЧТЕНИЯ ФАЙЛА --'
                sorted_files[file_name][1] = '-- ОШИБКА ЧТЕНИЯ ФАЙЛА --'
                sorted_files[file_name][3] = False

    # text_plate(surface, images, 630, 100, 660, 800, '#03193F', '#8ED7FF', 150, noise)

    # Слоты сохранений
    text_plate(surface, images, 630, 100, 660, 840, 'black', '#8ED7FF', 150, noise)
    line = pygame.Surface((630, 2))
    line.fill('white')
    for counter_ in range(11):
        if counter_ == 0:
            text = '<Быстрое сохранение> '
            filename = 'quicksave.sav'
        else:
            surface.blit(line, (645, 100 + (counter_ * 75)))
            text = 'Сохранение ' + str(counter_) + '. '
            filename = 'savegame' + str(counter_) + '.sav'
        try:
            text2 = sorted_files[filename][0]
            text3 = sorted_files[filename][1]
            if sorted_files[filename][1] == game_state['current_version']:
                text3_color = 'white'
            else:
                text3_color = 'red'
            text4 = sorted_files[filename][2]
        except KeyError:
            text2 = 'Нет файла'
            text3 = ''
            text3_color = 'white'
            text4 = ''
        display_text(text, 500, surface, fonts['text_20'], 20, 642, 107 + (counter_ * 75), 'black')
        display_text(text, 500, surface, fonts['text_20'], 20, 640, 105 + (counter_ * 75), 'white')
        display_text(text4, 500, surface, fonts['text_20'], 20, 642, 142 + (counter_ * 75), 'black')
        display_text(text4, 500, surface, fonts['text_20'], 20, 640, 140 + (counter_ * 75), 'white')
        display_text(text2, 500, surface, fonts['text_20'], 20, 842, 107 + (counter_ * 75), 'black')
        display_text(text2, 500, surface, fonts['text_20'], 20, 840, 105 + (counter_ * 75), 'white')
        display_text(text3, 500, surface, fonts['text_20'], 20, 842, 142 + (counter_ * 75), 'black')
        display_text(text3, 500, surface, fonts['text_20'], 20, 840, 140 + (counter_ * 75), text3_color)
        action = ''
        if not main_menu:
            action = create_button('Сохранить', action, 'save', game_settings['scr_mult'], 1080, 115 + (counter_ * 75), 100, 40, fonts['text_20'], surface, control_click, sounds, channel_1, color='#03193F', color_line='orange', alpha=150)
        else:
            none = create_button('Сохранить', action, 'save', game_settings['scr_mult'], 1080, 115 + (counter_ * 75), 100, 40, fonts['text_20'], surface, control_click, sounds, channel_1, color='black', color_line='grey', alpha=150)
        if text2 != 'Нет файла':
            action = create_button('Загрузить', action, 'load', game_settings['scr_mult'], 980, 115 + (counter_ * 75), 100, 40, fonts['text_20'], surface, control_click, sounds, channel_1, color='#03193F', color_line='green', alpha=150)
            action = create_button('Удалить', action, 'delete', game_settings['scr_mult'], 1180, 115 + (counter_ * 75), 100, 40, fonts['text_20'], surface, control_click, sounds, channel_1, color='#03193F', color_line='red', alpha=150)
        else:
            none = create_button('Загрузить', action, 'load', game_settings['scr_mult'], 980, 115 + (counter_ * 75), 100, 40, fonts['text_20'], surface, control_click, sounds, channel_1, color='black', color_line='grey', alpha=150)
            none = create_button('Удалить', action, 'delete', game_settings['scr_mult'], 1180, 115 + (counter_ * 75), 100, 40, fonts['text_20'], surface, control_click, sounds, channel_1, color='black', color_line='grey', alpha=150)

        if action == 'save':
            save_game_state(game_state, persons_database, planet_database, houses_database, 'savegame/' + filename)
            game_state['error_text'] = 'Игра сохранена'
            game_state['error_counter'] = 240
            files_located = []
        elif action == 'load':
            if os.path.isfile('savegame/' + filename):
                del persons_database
                del game_state
                del planet_database
                game_state, persons_database, planet_database, houses_database = load_game_state('savegame/' + filename)
                game_state['error_text'] = 'Игра загружена'
                game_state['error_counter'] = 240
                interface_mode = ''
        elif action == 'delete':
            try:
                os.remove('savegame/' + filename)
                game_state['error_text'] = 'Сохранение удалено'
                game_state['error_counter'] = 240
                files_located = []
            except FileNotFoundError:
                pass

    return game_settings, game_state, break_, interface_mode, files_located, sorted_files, persons_database, planet_database, houses_database


def checkpoint(surface, value, x, y, color, scr_mult, control_click, sounds, channel_1):
    checkbox_hbox = pygame.Rect(x / scr_mult, y / scr_mult, 20 / scr_mult, 20 / scr_mult)
    box_surface = pygame.Surface((20,20))
    box2_surface = pygame.Surface((18,18))
    check_surface = pygame.Surface((14,14))
    box_surface.fill(color)
    box2_surface.fill('black')
    check_surface.fill(color)
    box_surface.blit(box2_surface, (1, 1))
    if value:
        box_surface.blit(check_surface, (3, 3))
    surface.blit(box_surface, (x, y))
    if checkbox_hbox.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] is False and control_click:
        channel_1.play(sounds['click_sound'])
        if value:
            value = False
        else:
            value = True
    return value


def interface_display(interface_mode, fonts, surface, images, sounds, noise, counter, person_list, genes_database, persons_database, houses_database, game_state, game_settings):

    helper_screen = pygame.Surface((1920, 1080), pygame.SRCALPHA)

    if interface_mode == 'genetics':
        color_palette = [
            '',
            '#7F0000',
            '#7F6A00',
            '#5B7F00',
            '#007F0E',
            '#007F7F',
            '#004A7F',
        ]
        # 03193F
        # 003500
        text_plate(surface, images, 600, 20, 720, 1002, '#003500', '#8ED7FF', 150, noise)
        line_v = pygame.Surface((2, 950))
        line_h = pygame.Surface((200, 2))
        plate = pygame.Surface((98, 48))
        helper_plate = pygame.Surface((300, 40), pygame.SRCALPHA)
        helper_plate.fill('black')
        helper_plate.set_alpha(200)
        line_v.fill('#8ED7FF')
        line_h.fill('#8ED7FF')
        surface.blit(line_v, (750, 50))
        surface.blit(line_h, (750, 50))
        surface.blit(line_v, (850, 50))
        surface.blit(line_v, (950, 50))

        cell_h = 60
        for ch in genes_database:
            if ch[-1:] == '0':
                marker = ch[:-1]
                # surface.blit(fonts['text_30'].render('[' + marker + ']', True, 'white'), (770, cell_h))
                for num in range(len(persons_database[person_list].genes)):
                    g = persons_database[person_list].genes[num]
                    g2 = persons_database[person_list].genes2[num]
                    biggest = 1
                    if genes_database[g[:4]]['dominant'] < genes_database[g2[:4]]['dominant']:
                        biggest = 2
                    elif genes_database[g[:4]]['dominant'] == genes_database[g2[:4]]['dominant']:
                        biggest = 3
                    if g[:3] == marker:
                        # gene_text1 = 0
                        # gene_text2 = 0
                        # if True: # g[-1:] == '+' or g[:1] == 'D':
                        gene_text1 = 1
                        plate.fill(color_palette[genes_database[g[:4]]['dominant']])
                        plate.set_alpha(255)
                        surface.blit(plate, (751, cell_h - 9))
                        display_text('[' + g[:4] + ']', 300, surface, fonts['text_30'], 30, 770, cell_h, 'white')
                        # Всплывающая подсказка
                        if pygame.Rect(751 / game_settings['scr_mult'], (cell_h - 9) / game_settings['scr_mult'], 98 / game_settings['scr_mult'], 48 / game_settings['scr_mult']).collidepoint(pygame.mouse.get_pos()):
                            helper_screen.blit(helper_plate, (pygame.mouse.get_pos()[0], pygame.mouse.get_pos()[1] - 40))
                            display_text(genes_database[g[:4]]['name'], 300, helper_screen, fonts['text_20'], 20, pygame.mouse.get_pos()[0] + 20, pygame.mouse.get_pos()[1] - 30, 'white')

                        if biggest == 2:
                            plate.fill('black')
                            plate.set_alpha(150)
                            surface.blit(plate, (751, cell_h - 9))
                        # else:
                        #     plate.fill('black')
                        #     plate.set_alpha(255)
                        #     surface.blit(plate, (751, cell_h - 9))
                        #     surface.blit(fonts['text_30'].render('???', True, 'black'), (775 + 1, cell_h + 1))
                        #     surface.blit(fonts['text_30'].render('???', True, 'white'), (775, cell_h))
                        # if True: # g2[-1:] == '+' or g2[:1] == 'D':
                        gene_text2 = 1
                        plate.fill(color_palette[genes_database[g2[:4]]['dominant']])
                        plate.set_alpha(255)
                        surface.blit(plate, (851, cell_h - 9))
                        display_text('[' + g2[:4] + ']', 300, surface, fonts['text_30'], 30, 870, cell_h, 'white')
                        # Всплывающая подсказка
                        if pygame.Rect(851 / game_settings['scr_mult'], (cell_h - 9) / game_settings['scr_mult'], 98 / game_settings['scr_mult'], 48 / game_settings['scr_mult']).collidepoint(pygame.mouse.get_pos()):
                            helper_screen.blit(helper_plate, (pygame.mouse.get_pos()[0], pygame.mouse.get_pos()[1] - 40))
                            display_text(genes_database[g2[:4]]['name'], 300, helper_screen, fonts['text_20'], 20, pygame.mouse.get_pos()[0] + 20, pygame.mouse.get_pos()[1] - 30, 'white')

                        if biggest == 1:
                            plate.fill('black')
                            plate.set_alpha(150)
                            surface.blit(plate, (851, cell_h - 9))
                        # else:
                        #     plate.fill('black')
                        #     plate.set_alpha(255)
                        #     surface.blit(plate, (851, cell_h - 9))
                        #     surface.blit(fonts['text_30'].render('???', True, 'black'), (875 + 1, cell_h + 1))
                        #     surface.blit(fonts['text_30'].render('???', True, 'white'), (875, cell_h))

                        if (biggest == 1 or biggest == 3) and gene_text1 == 1:
                            display_text(genes_database[g[:4]]['name'], 300, surface, fonts['text_20'], 20, 980, cell_h + 5, 'white')
                        elif biggest == 2 and gene_text2 == 1:
                            display_text(genes_database[g2[:4]]['name'], 300, surface, fonts['text_20'], 20, 980, cell_h + 5, 'white')

                cell_h += 50

        for dna in range(75, 1025, 50):
            surface.blit(line_h, (750, dna + 25))
            x_shift = 30 * math.sin(math.pi * dna + ((counter / 10) + dna))
            x1 = 660 + int(x_shift)
            x2 = 660 - int(x_shift)
            pygame.draw.circle(surface, '#8ED7FF', (x1, dna), 10, 4)
            pygame.draw.circle(surface, '#8ED7FF', (x2, dna), 10, 4)
            xx1 = min(x1, x2) + 10
            xx2 = max(x1, x2) - 10
            if xx2 - xx1 > 0:
                line = pygame.Surface((xx2 - xx1, 6))
                line.fill('#8ED7FF')
                surface.blit(line, (xx1, dna - 3))

    elif interface_mode == 'traits':
        text_plate(surface, images, 600, 20, 720, 1002, '#03193F', '#8ED7FF', 150, noise)

    elif interface_mode == 'relations':
        text_plate(surface, images, 600, 20, 720, 1002, '#03193F', '#8ED7FF', 150, noise)

    elif interface_mode == 'knowledge':
        text_plate(surface, images, 600, 20, 720, 1002, '#544600', '#8ED7FF', 150, noise)
        plate = pygame.Surface((198, 48))
        grade_1_knowledge = persons_database[person_list].knowledge_1
        grade_2_knowledge = persons_database[person_list].knowledge_2
        grade_3_knowledge = persons_database[person_list].knowledge_3

        dif = knowledge_caste_allowance[persons_database[person_list].caste][1] - len(grade_1_knowledge)
        if dif > 0:
            for c in range(dif):
                grade_1_knowledge.append('Свободный слот')
        dif = knowledge_caste_allowance[persons_database[person_list].caste][2] - len(grade_2_knowledge)
        if dif > 0:
            for c in range(dif):
                grade_2_knowledge.append('Свободный слот')
        dif = knowledge_caste_allowance[persons_database[person_list].caste][3] - len(grade_3_knowledge)
        if dif > 0:
            for c in range(dif):
                grade_3_knowledge.append('Свободный слот')

        # Общие знания
        cell_h = 60
        cell_w = 660
        display_text('Общие знания:', 300, surface, fonts['text_30'], 30, 630, cell_h, 'white')
        cell_h += 60
        for ck in persons_database[person_list].knowledge_0:
            plate.fill('#3D140E')
            subplate = pygame.Surface((min(200, persons_database[person_list].knowledge_0[ck]) * 2 - 2, 48))
            subplate.fill('#005151')
            plate.blit(subplate, (0,0))
            surface.blit(plate, (cell_w, cell_h))
            display_text(ck, 180, surface, fonts['text_20'], 20, cell_w + 10, cell_h + 5, 'white')
            cell_w += 200
            if cell_w == 1260:
                cell_w = 660
                cell_h += 50

        # Знания 1 уровня
        if len(grade_1_knowledge) > 0:
            cell_h += 80
            cell_w = 660
            display_text('Модули знания 1 уровня:', 300, surface, fonts['text_30'], 30, 630, cell_h, 'white')
            cell_h += 60
            for ck in grade_1_knowledge:
                if ck == 'Свободный слот':
                    plate.fill('#404040')
                else:
                    plate.fill('#004A7F')
                surface.blit(plate, (cell_w, cell_h))
                display_text(ck, 180, surface, fonts['text_20'], 20, cell_w + 10, cell_h + 5, 'white')
                cell_w += 200
                if cell_w == 1260:
                    cell_w = 660
                    cell_h += 50

        # Знания 2 уровня
        if len(grade_2_knowledge) > 0:
            cell_h += 80
            cell_w = 660
            display_text('Модули знания 2 уровня:', 300, surface, fonts['text_30'], 30, 630, cell_h, 'white')
            cell_h += 60
            for ck in grade_2_knowledge:
                if ck == 'Свободный слот':
                    plate.fill('#404040')
                else:
                    plate.fill('#00137F')
                surface.blit(plate, (cell_w, cell_h))
                display_text(ck, 180, surface, fonts['text_20'], 20, cell_w + 10, cell_h + 5, 'white')
                cell_w += 200
                if cell_w == 1260:
                    cell_w = 660
                    cell_h += 50

        # Знания 3 уровня
        if len(grade_3_knowledge) > 0:
            cell_h += 80
            cell_w = 660
            display_text('Модули знания 3 уровня:', 300, surface, fonts['text_30'], 30, 630, cell_h, 'white')
            cell_h += 60
            for ck in grade_3_knowledge:
                if ck == 'Свободный слот':
                    plate.fill('#404040')
                else:
                    plate.fill('#21007F')
                surface.blit(plate, (cell_w, cell_h))
                display_text(ck, 180, surface, fonts['text_20'], 20, cell_w + 10, cell_h + 5, 'white')
                cell_w += 200
                if cell_w == 1260:
                    cell_w = 660
                    cell_h += 50

    elif interface_mode == 'implants':
        text_plate(surface, images, 600, 20, 720, 1002, '#03193F', '#8ED7FF', 150, noise)

    surface.blit(helper_screen, (0, 0))

    return