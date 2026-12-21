import ctypes
import math
import os
import random
import sys

import pygame

from functions_interface import interface_display, checkpoint, settings_interface, saveload_screen
from functions_general import controls, display_text, text_plate, shifter, create_button, signed_angle_deg
from functions_generators import person_generator, person_data, person_ava
from genes_database import genes_database


def general_interface(surface, screen, game_state, game_settings, images, fonts, sounds, channel_1, persons_database, planet_database, houses_database):

    # Инициализация
    clock = pygame.time.Clock()
    helper_plate = pygame.Surface((300, 80), pygame.SRCALPHA)
    helper_plate.fill('black')
    helper_plate.set_alpha(200)

    alpha = 200
    counter = 0
    noise = 0
    ava = ''
    interface_mode = ''
    old_interface_mode = ''
    action_mode = ''
    local_mode = ''
    show_mode = ''
    old_show_mode = ''

    person_list = 0
    person_list_max = len(persons_database) - 1
    person_list_min = 0
    files_located, sorted_files = [], {}

    iden_hbox = pygame.Rect(1180 / game_settings['scr_mult'], 380 / game_settings['scr_mult'], 40 / game_settings['scr_mult'], 40 / game_settings['scr_mult'])
    salm_hbox = pygame.Rect(600 / game_settings['scr_mult'], 530 / game_settings['scr_mult'], 40 / game_settings['scr_mult'], 40 / game_settings['scr_mult'])
    hades_hbox = pygame.Rect(680 / game_settings['scr_mult'], 700 / game_settings['scr_mult'], 40 / game_settings['scr_mult'], 40 / game_settings['scr_mult'])
    capri_hbox = pygame.Rect(1360 / game_settings['scr_mult'], 670 / game_settings['scr_mult'], 40 / game_settings['scr_mult'], 40 / game_settings['scr_mult'])
    harappa_hbox = pygame.Rect(460 / game_settings['scr_mult'], 620 / game_settings['scr_mult'], 40 / game_settings['scr_mult'], 40 / game_settings['scr_mult'])
    istar_hbox = pygame.Rect(970 / game_settings['scr_mult'], 250 / game_settings['scr_mult'], 40 / game_settings['scr_mult'], 40 / game_settings['scr_mult'])
    cradle_hbox = pygame.Rect(530 / game_settings['scr_mult'], 300 / game_settings['scr_mult'], 40 / game_settings['scr_mult'], 40 / game_settings['scr_mult'])
    ogun_hbox = pygame.Rect(1280 / game_settings['scr_mult'], 200 / game_settings['scr_mult'], 40 / game_settings['scr_mult'], 40 / game_settings['scr_mult'])
    kronos_hbox = pygame.Rect(1000 / game_settings['scr_mult'], 580 / game_settings['scr_mult'], 40 / game_settings['scr_mult'], 40 / game_settings['scr_mult'])
    planets = {
        'Иден': [[], (1180, 380), 1185, 425, 'Планета Иден', iden_hbox, 0, 'eden'],
        'Саламанка': [[], (600, 530), 580, 555, 'Планета Саламанка', salm_hbox, 0, 'salam'],
        'Гадес II': [[], (680, 700), 670, 745, 'Планета Гадес II', hades_hbox, 0, 'hades'],
        'Капри VI': [[], (1360, 670), 1355, 715, 'Планета Капри VI', capri_hbox, 0, 'capri'],
        'Хараппа': [[], (460, 620), 450, 665, 'Планета Хараппа ', harappa_hbox, 0, 'hara'],
        'Иштар III': [[], (970, 250), 960, 295, 'Планета Иштар ', istar_hbox, 0, 'istar'],
        'Колыбель': [[], (530, 300), 520, 355, 'Планета Колыбель ', cradle_hbox, 0, 'cradle'],
        'Огун V': [[], (1280, 200), 1280, 245, 'Планета Огун V ', ogun_hbox, 0, 'ogun'],
        'Кронос I': [[], (1000, 580), 990, 625, 'Планета Кронос I ', kronos_hbox, 0, 'kronos'],
    }

    for p in planets:
        for n in range(1,41):
            planets[p][0].append(pygame.image.load("images/ui/" + planets[p][7] + "_rotation/" + planets[p][7] + str(n) + ".png").convert_alpha())

    # Флаеры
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


    while True:

        clock.tick(60)
        fps = int(clock.get_fps())
        control_click, mouse_wheel, game_state, game_settings, persons_database, planet_database, houses_database, ava, break_, interface_mode, local_mode = controls(game_state, game_settings, persons_database, planet_database, houses_database, ava, interface_mode, local_mode)
        helper_screen = pygame.Surface((1920, 1080), pygame.SRCALPHA)
        counter += 1
        if counter > 59:
            counter = 0
        if game_state['esc_timer'] > 0:
            game_state['esc_timer'] -= 1
        if game_state['error_counter'] > 0:
            game_state['error_counter'] -= 1
        else:
            game_state['error_text'] = ''
        noise = int(counter/10)
        if mouse_wheel < 0:
            person_list += 1
            ava = ''
        elif mouse_wheel > 0:
            person_list -= 1
            ava = ''
        if person_list < person_list_min:
            person_list = person_list_max
        elif person_list > person_list_max:
            person_list = person_list_min
        if old_interface_mode != interface_mode:
            local_mode = ''
            old_interface_mode = interface_mode
        if counter/5 == int(counter/5):
            planets['Иден'][6] += 1
            planets['Гадес II'][6] += 1
            planets['Иштар III'][6] += 1
            planets['Хараппа'][6] += 1
            planets['Огун V'][6] += 1
        if counter/7 == int(counter/7):
            planets['Саламанка'][6] += 1
            planets['Капри VI'][6] += 1
            planets['Кронос I'][6] += 1
            planets['Колыбель'][6] += 1
        for p in planets:
            if planets[p][6] == 40:
                planets[p][6] = 0
        if interface_mode != 'save_load':
            files_located, sorted_files = [], {}

        person_info = person_data(person_list, persons_database)
        if old_show_mode != show_mode:
            ava = ''
            old_show_mode = show_mode
        if ava == '':
            ava, error_text, error_counter = person_ava(person_list, persons_database, images, show_mode, game_state['error_text'], game_state['error_counter'])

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
                    left_fliers[lf][3] = random.randint(0,120)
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
                    right_fliers[rf][3] = random.randint(0,120)
                    right_fliers[rf][0] = - 25

        surface.blit(images['window_1'], (0, 0))

        # # Графическое окно
        if interface_mode == 'empire':
            marker_surf = pygame.Surface((40, 40), pygame.SRCALPHA)
            marker_surf.blit(images['map_marker'], (0, 0))
            count = abs(int(counter / 1.5) - 20)
            scaled = pygame.transform.scale(marker_surf, (count, 40))
            text_plate(surface, images, 380, 50, 1100, 800, '#161616', '#8ED7FF', alpha, noise)
            for p in planets:
                # Вращающаяся планета
                surface.blit(planets[p][0][planets[p][6]], planets[p][1])
                # Тень, следящая за курсором
                center_pos = (planets[p][1][0] + 20, planets[p][1][1] + 20)
                center_pos_hbox = (center_pos[0] / game_settings['scr_mult'], center_pos[1] / game_settings['scr_mult'])
                p1 = (pygame.mouse.get_pos()[0], pygame.mouse.get_pos()[1])
                deg = int(signed_angle_deg(center_pos_hbox, p1, center_pos_hbox, (center_pos_hbox[0], center_pos_hbox[1] + 20)))
                dist = math.dist(p1, center_pos_hbox)
                if dist > 40:
                    if dist > 160:
                        shade_pic = images['planet_shade2']
                    elif dist > 120:
                        shade_pic = images['planet_shade4']
                    elif dist > 80:
                        shade_pic = images['planet_shade']
                    else:
                        shade_pic = images['planet_shade3']
                    rotated_shadow = pygame.transform.rotate(shade_pic, deg)
                    new_shadow = rotated_shadow.get_rect(center=center_pos)
                    surface.blit(rotated_shadow, new_shadow.topleft)
                # Имя планеты
                display_text(p, 70, surface, fonts['text_20'], 20, planets[p][2], planets[p][3], 'white')
                # Маркер присутствия
                if game_state['current_planet'] == p:
                    surface.blit(scaled, (planets[p][1][0] + 20 - int(count/2), planets[p][1][1] - 45))
                # Всплывающий тултип
                if planets[p][5].collidepoint(pygame.mouse.get_pos()):
                    text_plate(surface, images, 5, 50, 360, 800, '#161616', '#8ED7FF', alpha, noise)
                    preview_surface = pygame.transform.scale(images[p], (350, 197))
                    surface.blit(preview_surface, (10, 55))
                    display_text('Планета ' + p, 350, surface, fonts['text_30'], 20, 20, 270, 'white')
                    helper_screen.blit(helper_plate, (pygame.mouse.get_pos()[0], pygame.mouse.get_pos()[1] - 40))
                    display_text(planets[p][4], 300, helper_screen, fonts['text_20'], 20, pygame.mouse.get_pos()[0] + 20, pygame.mouse.get_pos()[1] - 30, 'white')
                    if game_state['current_planet'] != p:
                        display_text('ОТПРАВИТЬСЯ', 300, helper_screen, fonts['text_20'], 20, pygame.mouse.get_pos()[0] + 20, pygame.mouse.get_pos()[1] + 5, 'white')
                    else:
                        display_text('Вы находитесь здесь', 300, helper_screen, fonts['text_20'], 20, pygame.mouse.get_pos()[0] + 20, pygame.mouse.get_pos()[1] + 5, 'white')
        elif interface_mode == 'tsting':
            text_plate(surface, images, 30, 50, 320, 620, '#03193F', '#8ED7FF', alpha, noise)
            if ava != '':
                surface.blit(ava, (40, 60))
        elif interface_mode == 'menu':
            game_settings, game_state, break_, interface_mode = settings_interface(surface, game_settings, game_state, False, sounds, images, fonts, channel_1, control_click, noise, break_, interface_mode)
            if break_ and game_settings['scr_res_x'] != screen.get_size()[0]:
                pygame.display.quit()
                pygame.init()
                screen = pygame.display.set_mode((1920 / game_settings['scr_mult'], 1080 / game_settings['scr_mult']))
                surface = pygame.Surface((1920, 1080))
                pygame.display.set_caption("The School")

        if interface_mode == 'save_load':
            print('Срусл')
            game_settings, game_state, break_, interface_mode, files_located, sorted_files, persons_database, planet_database, houses_database = saveload_screen(surface, game_settings, game_state, False, sounds, images, fonts, channel_1, control_click, noise, break_, interface_mode, files_located, sorted_files, persons_database, planet_database, houses_database)

        # Информационное окно
        text_plate(surface, images, 1620, 855, 250, 120, '#03193F', '#8ED7FF', alpha, noise)
        display_text('Планета: ' + str(game_state['current_planet']), 230, surface, fonts['text_20'], 20, 1635, 870, 'white')
        display_text('Финансы: ' + str(game_state['money']), 230, surface, fonts['text_20'], 20, 1635, 900, 'white')
        display_text('Цикл: ' + str(game_state['current_turn']), 230, surface, fonts['text_20'], 20, 1635, 930, 'white')

        # Кнопка

        interface_mode = create_button('Школа', interface_mode, 'school', game_settings['scr_mult'], 150, 975, 250, 120, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)
        interface_mode = create_button('Планета', interface_mode, 'cplanet', game_settings['scr_mult'], 405, 975, 250, 120, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)
        interface_mode = create_button('Империя', interface_mode, 'empire', game_settings['scr_mult'], 660, 975, 250, 120, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)
        interface_mode = create_button('База данных', interface_mode, 'datbas', game_settings['scr_mult'], 915, 975, 250, 120, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)
        interface_mode = create_button('Тестирование', interface_mode, 'tsting', game_settings['scr_mult'], 1170, 975, 250, 120, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)

        interface_mode = create_button('Меню', interface_mode, 'menu', game_settings['scr_mult'], 1620, 0, 250, 40, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)
        action_mode = create_button('ЗАВЕРШИТЬ ХОД', action_mode, 'endtrn', game_settings['scr_mult'], 1620, 975, 250, 120, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='gold', alpha=150)

        if interface_mode[:6] == 'empire':
            for p in planets:
                if planets[p][5].collidepoint(pygame.mouse.get_pos()) and control_click:
                    if game_state['current_planet'] != p:
                        game_state['current_planet'] = p
                        game_state['current_turn'] += 1
                        break_ = True

        elif interface_mode[:6] == 'tsting':
            local_mode = create_button('Генетика', local_mode, 'genetics',  game_settings['scr_mult'],355, 50, 180, 60, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)
            local_mode = create_button('Качества', local_mode, 'traits',  game_settings['scr_mult'],355, 115, 180, 60, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)
            local_mode = create_button('Знания', local_mode, 'knowledge',  game_settings['scr_mult'],355, 180, 180, 60, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)
            local_mode = create_button('Импланты', local_mode, 'implants',  game_settings['scr_mult'],355, 245, 180, 60, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)
            local_mode = create_button('Отношения', local_mode, 'relations',  game_settings['scr_mult'],355, 310, 180, 60, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)

            show_mode = create_button('Костюм', show_mode, 'off',  game_settings['scr_mult'],355, 610, 180, 60, fonts['text_30'], surface, control_click, sounds, channel_1, color='#03193F', color_line='#8ED7FF', alpha=150)

        interface_display(local_mode, fonts, surface, images, sounds, noise, counter, person_list, genes_database, persons_database, houses_database, game_state, game_settings)

        if action_mode == 'endtrn':
            game_state['current_turn'] += 1
            action_mode = ''

        # Сообщение об ошибке
        if game_state['error_text'] != '':
            if game_state['error_text'][:4] == 'Игра':
                color = 'black'
            else:
                color = '#992300'
            text_plate(surface, images, 760, 480, 400, 62, color, '#8ED7FF', alpha, noise)
            display_text(game_state['error_text'], 400, surface, fonts['text_20'], 20, 780, 500, 'white')

        surface.blit(helper_screen, (0, 0))
        surface.blit(fonts['text_20'].render('FPS:' + str(fps), True, 'white'), (10, 1050))

        surface_res = pygame.Surface((1920 / game_settings['scr_mult'], 1080 / game_settings['scr_mult']))
        pygame.transform.smoothscale(surface, (1920 / game_settings['scr_mult'], 1080 / game_settings['scr_mult']), dest_surface=surface_res)
        screen.blit(surface_res, (0, 0))
        pygame.display.flip()

        if break_:
            print(game_state['current_mode'])
            break

    return game_state, game_settings, screen, persons_database, planet_database, houses_database


