import ctypes
import os
import random
import sys

import pygame

from functions_interface import interface_display
from functions_general import controls, display_text, text_plate, shifter, create_button
from functions_generators import person_generator, person_data, person_ava
from genes_database import genes_database


def general_interface(surface, screen, game_state, images, fonts, persons_database, planet_database):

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

    iden_hbox = pygame.Rect(1180, 380, 40, 40)
    salm_hbox = pygame.Rect(600, 530, 40, 40)
    hades_hbox = pygame.Rect(680, 700, 40, 40)
    capri_hbox = pygame.Rect(1360, 670, 40, 40)
    harappa_hbox = pygame.Rect(460, 620, 40, 40)
    istar_hbox = pygame.Rect(970, 250, 40, 40)
    cradle_hbox = pygame.Rect(530, 300, 40, 40)
    ogun_hbox = pygame.Rect(1280, 200, 40, 40)
    kronos_hbox = pygame.Rect(1000, 580, 40, 40)
    planets = {
        'Иден': ['', (1180, 380), 1185, 425, 'Планета Иден (Дом Ариано)', iden_hbox],
        'Саламанка': ['', (600, 530), 580, 555, 'Планета Саламанка (Дом Хризолит)', salm_hbox],
        'Гадес II': ['', (680, 700), 670, 745, 'Планета Гадес II', hades_hbox],
        'Капри VI': ['', (1360, 670), 1355, 715, 'Планета Капри VI', capri_hbox],
        'Хараппа': ['', (460, 620), 450, 665, 'Планета Хараппа ', harappa_hbox],
        'Иштар III': ['', (970, 250), 960, 285, 'Планета Иштар ', istar_hbox],
        'Колыбель': ['', (530, 300), 520, 355, 'Планета Колыбель ', cradle_hbox],
        'Огун V': ['', (1280, 200), 1280, 245, 'Планета Огун V ', ogun_hbox],
        'Кронос I': ['', (1000, 580), 990, 625, 'Планета Кронос I ', kronos_hbox],
    }

    eden_rotation = []
    for n in range(1,40):
        eden_rotation.append(pygame.image.load("images/ui/eden_rotation/eden" + str(n) + ".png").convert_alpha())
    eden_phase = 0
    salam_rotation = []
    for n in range(1,40):
        salam_rotation.append(pygame.image.load("images/ui/salam_rotation/salam" + str(n) + ".png").convert_alpha())
    salam_phase = 0
    hades_rotation = []
    for n in range(1,40):
        hades_rotation.append(pygame.image.load("images/ui/hades_rotation/hades" + str(n) + ".png").convert_alpha())
    hades_phase = 0
    capri_rotation = []
    for n in range(1,41):
        capri_rotation.append(pygame.image.load("images/ui/capri_rotation/capri" + str(n) + ".png").convert_alpha())
    capri_phase = 0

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
        control_click, mouse_wheel, persons_database, game_state, planet_database, ava, break_ = controls(persons_database, game_state, planet_database, ava)
        helper_screen = pygame.Surface((1920, 1080), pygame.SRCALPHA)
        counter += 1
        if counter > 59:
            counter = 0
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
            eden_phase += 1
            hades_phase += 1
            if eden_phase == 39:
                eden_phase = 0
            if hades_phase == 39:
                hades_phase = 0
        if counter/7 == int(counter/7):
            salam_phase += 1
            capri_phase += 1
            if salam_phase == 39:
                salam_phase = 0
            if capri_phase == 40:
                capri_phase = 0

        person_info = person_data(person_list, persons_database)
        if old_show_mode != show_mode:
            ava = ''
            old_show_mode = show_mode
        if ava == '':
            ava, error_text, error_counter = person_ava(person_list, persons_database, images, show_mode, game_state['error_text'], game_state['error_counter'])

        # Фон
        if game_state['current_planet'] == 'Иден':
            surface.blit(images['planet_green_bg'], (0, 0))
        elif game_state['current_planet'] == 'Саламанка':
            surface.blit(images['planet_desert_bg'], (0, 0))
        elif game_state['current_planet'] == 'Гадес II':
            surface.blit(images['planet_ice_bg'], (0, 0))
        elif game_state['current_planet'] == 'Капри VI':
            surface.blit(images['planet_industrial_bg'], (0, 0))
        elif game_state['current_planet'] == 'Хараппа':
            surface.blit(images['planet_jungle_bg'], (0, 0))
        elif game_state['current_planet'] == 'Иштар III':
            surface.blit(images['planet_acid_bg'], (0, 0))
        elif game_state['current_planet'] == 'Колыбель':
            surface.blit(images['planet_primordial_bg'], (0, 0))
        elif game_state['current_planet'] == 'Огун V':
            surface.blit(images['planet_volcano_bg'], (0, 0))
        elif game_state['current_planet'] == 'Кронос I':
            surface.blit(images['planet_gas_bg'], (0, 0))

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
            text_plate(surface, images, 230, 50, 1400, 800, '#161616', '#8ED7FF', alpha, noise)
            for p in planets:
                if p == 'Иден':
                    surface.blit(eden_rotation[eden_phase], planets[p][1])
                elif p == 'Саламанка':
                    surface.blit(salam_rotation[salam_phase], planets[p][1])
                elif p == 'Гадес II':
                    surface.blit(hades_rotation[hades_phase], planets[p][1])
                elif p == 'Капри VI':
                    surface.blit(capri_rotation[capri_phase], planets[p][1])
                # else:
                #     surface.blit(planets[p][0], planets[p][1])
                display_text(p, 70, surface, fonts['text_20'], 20, planets[p][2], planets[p][3], 'white')
                if game_state['current_planet'] == p:
                    surface.blit(scaled, (planets[p][1][0] + 20 - int(count/2), planets[p][1][1] - 45))
                if planets[p][5].collidepoint(pygame.mouse.get_pos()):
                    helper_screen.blit(helper_plate, (pygame.mouse.get_pos()[0], pygame.mouse.get_pos()[1] - 40))
                    display_text(planets[p][4], 300, helper_screen, fonts['text_20'], 20, pygame.mouse.get_pos()[0] + 20, pygame.mouse.get_pos()[1] - 30, 'white')
                    if game_state['current_planet'] != p:
                        display_text('ОТПРАВИТЬСЯ', 300, helper_screen, fonts['text_20'], 20, pygame.mouse.get_pos()[0] + 20, pygame.mouse.get_pos()[1] + 5, 'white')
                    else:
                        display_text('Вы находитесь здесь', 300, helper_screen, fonts['text_20'], 20, pygame.mouse.get_pos()[0] + 20, pygame.mouse.get_pos()[1] + 5, 'white')

            pygame.draw.circle(surface, '#466971', (480, 630), 25)
            pygame.draw.circle(surface, '#F3E176', (990, 260), 15)
            pygame.draw.circle(surface, '#544DAC', (550, 320), 25)
            pygame.draw.circle(surface, '#EB6E3D', (1300, 220), 15)
            pygame.draw.circle(surface, '#585DB9', (1020, 600), 20)

        elif interface_mode == 'tsting':
            text_plate(surface, images, 30, 50, 320, 620, '#03193F', '#8ED7FF', alpha, noise)
            if ava != '':
                surface.blit(ava, (40, 60))

        # Информационное окно
        text_plate(surface, images, 1620, 855, 250, 120, '#03193F', '#8ED7FF', alpha, noise)
        display_text('Планета: ' + str(game_state['current_planet']), 230, surface, fonts['text_20'], 20, 1635, 870, 'white')
        display_text('Финансы: ' + str(game_state['money']), 230, surface, fonts['text_20'], 20, 1635, 900, 'white')
        display_text('Цикл: ' + str(game_state['current_turn']), 230, surface, fonts['text_20'], 20, 1635, 930, 'white')

        # Кнопка

        interface_mode = create_button('Школа', interface_mode, 'school', 150, 975, 250, 120, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)
        interface_mode = create_button('Планета', interface_mode, 'cplanet', 405, 975, 250, 120, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)
        interface_mode = create_button('Империя', interface_mode, 'empire', 660, 975, 250, 120, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)
        interface_mode = create_button('База данных', interface_mode, 'datbas', 915, 975, 250, 120, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)
        interface_mode = create_button('Тестирование', interface_mode, 'tsting', 1170, 975, 250, 120, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)

        action_mode = create_button('ЗАВЕРШИТЬ ХОД', action_mode, 'endtrn', 1620, 975, 250, 120, fonts['text_30'], surface, control_click, color='#03193F', color_line='gold', alpha=150)

        if interface_mode[:6] == 'empire':
            for p in planets:
                if planets[p][5].collidepoint(pygame.mouse.get_pos()) and control_click:
                    if game_state['current_planet'] != p:
                        game_state['current_planet'] = p
                        game_state['current_turn'] += 1
                        break_ = True

        elif interface_mode[:6] == 'tsting':
            local_mode = create_button('Генетика', local_mode, 'genetics', 355, 50, 180, 60, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)
            local_mode = create_button('Качества', local_mode, 'traits', 355, 115, 180, 60, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)
            local_mode = create_button('Знания', local_mode, 'knowledge', 355, 180, 180, 60, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)
            local_mode = create_button('Импланты', local_mode, 'implants', 355, 245, 180, 60, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)
            local_mode = create_button('Отношения', local_mode, 'relations', 355, 310, 180, 60, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)

            show_mode = create_button('Костюм', show_mode, 'off', 355, 610, 180, 60, fonts['text_30'], surface, control_click, color='#03193F', color_line='#8ED7FF', alpha=150)

        interface_display(local_mode, fonts, surface, images, noise, counter, person_list, genes_database, persons_database, game_state)

        if action_mode == 'endtrn':
            game_state['current_turn'] += 1
            action_mode = ''

        # Сообщение об ошибке
        if game_state['error_text'] != '':
            text_plate(surface, images, 760, 480, 400, 62, '#992300', '#8ED7FF', alpha, noise)
            display_text(game_state['error_text'], 400, surface, fonts['text_20'], 20, 780, 500, 'white')

        surface.blit(helper_screen, (0, 0))
        surface.blit(fonts['text_20'].render('FPS:' + str(fps), True, 'white'), (10, 1050))
        screen.blit(surface, (0, 0))
        pygame.display.flip()

        if break_:
            break

    return persons_database, game_state, planet_database


