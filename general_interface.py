import ctypes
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
    planets = {
        'Иден': [images['eden1'], (1180, 380), 1185, 425, 'Планета Иден (Дом Ариано)', iden_hbox],
        'Саламанка': [images['salam'], (600, 530), 580, 555, 'Планета Саламанка (Дом Хризолит)', salm_hbox],
        'Гадес II': [images['hadesII'], (680, 700), 670, 745, 'Планета Гадес II', hades_hbox],
        'Капри VI': [images['capriVI'], (1365, 670), 1355, 705, 'Планета Капри VI', capri_hbox],
    }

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
        if counter > 60:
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

        person_info = person_data(person_list, persons_database)
        if old_show_mode != show_mode:
            ava = ''
            old_show_mode = show_mode
        if ava == '':
            ava, error_text, error_counter = person_ava(person_list, persons_database, images, show_mode, game_state['error_text'], game_state['error_counter'])

        # Фон
        if game_state['current_planet'] == 'Иден':
            surface.blit(images['planet_green_bg'], (0, - 100))
        elif game_state['current_planet'] == 'Саламанка':
            surface.blit(images['planet_desert_bg'], (0, - 100))
        elif game_state['current_planet'] == 'Гадес II':
            surface.blit(images['planet_ice_bg'], (0, - 100))
        elif game_state['current_planet'] == 'Капри VI':
            surface.blit(images['planet_industrial_bg'], (0, - 100))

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
                surface.blit(planets[p][0], planets[p][1])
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

            # surface.blit(images['eden1'], (1180,380))
            # display_text('Иден', 50, surface, fonts['text_20'], 20, 1185, 425, 'white')
            # pygame.draw.circle(surface, '#BC4B00', (620, 550), 15)
            # display_text('Саламанка', 50, surface, fonts['text_20'], 20, 580, 555, 'white')
            pygame.draw.circle(surface, 'grey', (550, 320), 25)
            pygame.draw.circle(surface, 'grey', (460, 620), 25)
            # # pygame.draw.circle(surface, 'white', (700, 720), 20)
            pygame.draw.circle(surface, 'grey', (1300, 220), 15)
            pygame.draw.circle(surface, 'grey', (970, 250), 15)
            # # pygame.draw.circle(surface, '#4800FF', (1385, 690), 25)
            pygame.draw.circle(surface, 'grey', (1020, 600), 20)
            # if iden_hbox.collidepoint(pygame.mouse.get_pos()):
            #     helper_screen.blit(helper_plate, (pygame.mouse.get_pos()[0], pygame.mouse.get_pos()[1] - 40))
            #     display_text('Планета Иден (Дом Ариано)', 300, helper_screen, fonts['text_20'], 20, pygame.mouse.get_pos()[0] + 20, pygame.mouse.get_pos()[1] - 30, 'white')
            #     if game_state['current_planet'] != 'Иден':
            #         display_text('ОТПРАВИТЬСЯ', 300, helper_screen, fonts['text_20'], 20, pygame.mouse.get_pos()[0] + 20, pygame.mouse.get_pos()[1] + 5, 'white')
            #     else:
            #         display_text('Вы находитесь здесь', 300, helper_screen, fonts['text_20'], 20, pygame.mouse.get_pos()[0] + 20, pygame.mouse.get_pos()[1] + 5, 'white')
            # elif salm_hbox.collidepoint(pygame.mouse.get_pos()):
            #     helper_screen.blit(helper_plate, (pygame.mouse.get_pos()[0], pygame.mouse.get_pos()[1] - 40))
            #     display_text('Планета Саламанка (Дом Хризолит)', 300, helper_screen, fonts['text_20'], 20, pygame.mouse.get_pos()[0] + 20, pygame.mouse.get_pos()[1] - 30, 'white')
            #     if game_state['current_planet'] != 'Саламанка':
            #         display_text('ОТПРАВИТЬСЯ', 300, helper_screen, fonts['text_20'], 20, pygame.mouse.get_pos()[0] + 20, pygame.mouse.get_pos()[1] + 5, 'white')
            #     else:
            #         display_text('Вы находитесь здесь', 300, helper_screen, fonts['text_20'], 20, pygame.mouse.get_pos()[0] + 20, pygame.mouse.get_pos()[1] + 5, 'white')
            # if game_state['current_planet'] == 'Иден':
            #     surface.blit(scaled, (1200 - int(count/2), 335))
            # elif game_state['current_planet'] == 'Саламанка':
            #     surface.blit(scaled, (620 - int(count/2), 485))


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
            if iden_hbox.collidepoint(pygame.mouse.get_pos()) and control_click:
                if game_state['current_planet'] != 'Иден':
                    game_state['current_planet'] = 'Иден'
                    game_state['current_turn'] += 1
                    break_ = True
            elif salm_hbox.collidepoint(pygame.mouse.get_pos()) and control_click:
                if game_state['current_planet'] != 'Саламанка':
                    game_state['current_planet'] = 'Саламанка'
                    game_state['current_turn'] += 1
                    break_ = True
            elif hades_hbox.collidepoint(pygame.mouse.get_pos()) and control_click:
                if game_state['current_planet'] != 'Гадес II':
                    game_state['current_planet'] = 'Гадес II'
                    game_state['current_turn'] += 1
                    break_ = True
            elif capri_hbox.collidepoint(pygame.mouse.get_pos()) and control_click:
                if game_state['current_planet'] != 'Капри VI':
                    game_state['current_planet'] = 'Капри VI'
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


