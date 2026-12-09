import random

import pygame

from classes import Person
from genes_database import genes_database
from knowledge_database import knowledge_database, knowledge_caste_allowance
from names_database import male_names_database, female_names_database, surnames_database, nobles_database
from planet_database import planet_database


def person_generator(persons_database, planet, caste=2, age=0, parent1='', parent2='', educated=0):
    new_person_index = max(list(persons_database)) + 1
    persons_database[new_person_index] = Person()
    persons_database[new_person_index].gender = random.randint(0, 1)
    persons_database[new_person_index].home_planet = planet
    persons_database[new_person_index].school_pos = 0
    persons_database[new_person_index].properties['hairstyle'] = str(random.randint(1,4))
    if persons_database[new_person_index].gender == 0:
        persons_database[new_person_index].name = male_names_database[planet][random.randint(0, len(male_names_database[planet]) - 1)]
    else:
        persons_database[new_person_index].name = female_names_database[planet][random.randint(0, len(female_names_database[planet]) - 1)]
    persons_database[new_person_index].call = ''
    if parent1 != '':
        print(new_person_index, persons_database[new_person_index].gender)
        if persons_database[new_person_index].name == persons_database[parent1].name:
            persons_database[new_person_index].call = 'II'
            if persons_database[parent1].call == 'II':
                persons_database[new_person_index].call = 'III'
            elif persons_database[parent1].call == 'III':
                persons_database[new_person_index].call = 'IV'
            elif persons_database[parent1].call == 'IV':
                persons_database[new_person_index].call = 'V'
        elif persons_database[new_person_index].name == persons_database[parent2].name:
            persons_database[new_person_index].call = 'II'
            if persons_database[parent2].call == 'II':
                persons_database[new_person_index].call = 'III'
            elif persons_database[parent2].call == 'III':
                persons_database[new_person_index].call = 'IV'
            elif persons_database[parent2].call == 'IV':
                persons_database[new_person_index].call = 'V'
        persons_database[new_person_index].parents.append(parent1)
        persons_database[new_person_index].parents.append(parent2)
        persons_database[parent1].children.append(new_person_index)
        persons_database[parent2].children.append(new_person_index)
        persons_database[new_person_index].surname = persons_database[parent1].surname
        persons_database[new_person_index].house = persons_database[parent1].house
        if persons_database[parent1].title < 5 or persons_database[parent2].title < 5:
            persons_database[new_person_index].title = 4
        persons_database[new_person_index].caste = min(persons_database[parent1].caste, persons_database[parent2].caste)

        # Генетика
        marker = ''
        for ch in genes_database:
            if ch[-1:] == '0':
                marker = ch[:-1]
                g1 = ''
                g2 = ''
                # Родитель 1
                for g in persons_database[parent1].genes:
                    if g[:3] == marker:
                        g1 = g[:4]
                for g in persons_database[parent1].genes2:
                    if g[:3] == marker:
                        g2 = g[:4]
                chance = random.randint(0,1)
                if chance == 1:
                    persons_database[new_person_index].genes.append(g1)
                else:
                    persons_database[new_person_index].genes.append(g2)
                # Родитель 2
                for g in persons_database[parent2].genes:
                    if g[:3] == marker:
                        g1 = g[:4]
                for g in persons_database[parent2].genes2:
                    if g[:3] == marker:
                        g2 = g[:4]
                chance = random.randint(0,1)
                if chance == 1:
                    persons_database[new_person_index].genes2.append(g1)
                else:
                    persons_database[new_person_index].genes2.append(g2)
        # persons_database = random_mutations(persons_database, new_person_index, planet, 1, 3)

    else:
        if caste == 0:
            persons_database[new_person_index].title = 4
            persons_database[new_person_index].surname = nobles_database[planet][random.randint(0, len(nobles_database[planet]) - 1)]
        elif caste != 4:
            persons_database[new_person_index].surname = surnames_database[planet][random.randint(0, len(surnames_database[planet]) - 1)]
            persons_database[new_person_index].title = 5
        else:
            persons_database[new_person_index].surname = ''
            persons_database[new_person_index].title = 5
        persons_database[new_person_index].house = ''
        persons_database[new_person_index].caste = caste

        # Генетика
        gene_pool = []
        marker = ''
        for ch in genes_database:
            if ch[-1:] == '0':
                marker = ch[:-1]
                for g in genes_database:
                    if g[:3] == marker:
                        for d in range(1, genes_database[g]['dominant'] + 1):
                            gene_pool.append(g)
                chance = random.randint(0,len(gene_pool) - 1)
                request = gene_pool[chance]
                if request not in planet_database[planet]['unfav_genes']:
                    persons_database[new_person_index].genes.append(request)
                else:
                    check = False
                    for f in planet_database[planet]['fav_genes']:
                        if f[:3] == marker:
                            persons_database[new_person_index].genes.append(f)
                            check = True
                            break
                    if not check:
                        chance = random.randint(0, len(gene_pool) - 1)
                        request = gene_pool[chance]
                        persons_database[new_person_index].genes.append(request)

                # ДНК2
                chance = random.randint(0, len(gene_pool) - 1)
                request = gene_pool[chance]
                if request not in planet_database[planet]['unfav_genes']:
                    persons_database[new_person_index].genes2.append(request)
                else:
                    check = False
                    for f in planet_database[planet]['fav_genes']:
                        if f[:3] == marker:
                            persons_database[new_person_index].genes2.append(f)
                            check = True
                            break
                    if not check:
                        chance = random.randint(0, len(gene_pool) - 1)
                        request = gene_pool[chance]
                        persons_database[new_person_index].genes2.append(request)

                marker = ''
                gene_pool = []
        if persons_database[new_person_index].caste != 3 or random.randint(0, 30) == 5:
            persons_database[new_person_index].knowledge_0['Универсальный язык'] = random.randint(85, 120)
        if persons_database[new_person_index].caste <= 1 or random.randint(0, 15) == 5:
            persons_database[new_person_index].knowledge_0['Этикет высшего общества'] = random.randint(65, 120)
        if persons_database[new_person_index].home_planet == 'Иден' or random.randint(0, 10) == 5:
            persons_database[new_person_index].knowledge_0['Язык и культура Идена'] = random.randint(85, 120)
        if persons_database[new_person_index].home_planet == 'Саламанка' or random.randint(0, 10) == 5:
            persons_database[new_person_index].knowledge_0['Язык и культура Саламанки'] = random.randint(85, 120)
        if age >= 12:
            if persons_database[new_person_index].caste != 3 or random.randint(0, 20) == 5:
                persons_database[new_person_index].knowledge_0['Общее образование'] = random.randint(min(age * 2, 100), 120)
        if age >= 25:
            if persons_database[new_person_index].caste < 3 or random.randint(0, 35) == 5:
                persons_database[new_person_index].knowledge_0['Образование 2 уровня'] = random.randint(45, 100)
            if persons_database[new_person_index].caste < 3:
                knowledge_pool = []
                for k in knowledge_database:
                    if knowledge_database[k]['rank'] == 1:
                        knowledge_pool.append(k)
                chance = random.randint(-5, len(knowledge_pool) - 1)
                if chance >= 0:
                    persons_database[new_person_index].knowledge_1.append(knowledge_pool[chance])
                    del knowledge_pool[chance]
                if age >= 35:
                    chance = random.randint(-5, len(knowledge_pool) - 1)
                    if chance >= 0:
                        persons_database[new_person_index].knowledge_1.append(knowledge_pool[chance])

        persons_database = random_mutations(persons_database, new_person_index, planet)

    persons_database[new_person_index].health = random.randint(40, 100) - (persons_database[new_person_index].caste * 10)
    if persons_database[new_person_index].health < 20:
        persons_database[new_person_index].health = 20
    persons_database[new_person_index].state = 1
    persons_database[new_person_index].age = age

    if educated != 0:
        if 'Общее образование' not in persons_database[new_person_index].knowledge_0:
            persons_database[new_person_index].knowledge_0['Общее образование'] = 100
        if 'Образование 2 уровня' not in persons_database[new_person_index].knowledge_0:
            chance = random.randint(-5, 5)
            if chance >= persons_database[new_person_index].caste:
                persons_database[new_person_index].knowledge_0['Образование 2 уровня'] = random.randint(65, 120)
        knowledge_pool = []
        for k in knowledge_database:
            if 0 < knowledge_database[k]['rank'] <= educated:
                knowledge_pool.append(k)
        limit = educated
        while True:
            chance = random.randint(0, len(knowledge_pool) - 1)
            if knowledge_database[knowledge_pool[chance]]['rank'] == 0:
                if len(persons_database[new_person_index].knowledge_0) <= knowledge_caste_allowance[persons_database[new_person_index].caste][knowledge_database[knowledge_pool[chance]]['rank']]:
                    persons_database[new_person_index].knowledge_0.append(knowledge_pool[chance])
            elif knowledge_database[knowledge_pool[chance]]['rank'] == 1:
                if len(persons_database[new_person_index].knowledge_1) <= knowledge_caste_allowance[persons_database[new_person_index].caste][knowledge_database[knowledge_pool[chance]]['rank']]:
                    persons_database[new_person_index].knowledge_1.append(knowledge_pool[chance])
            elif knowledge_database[knowledge_pool[chance]]['rank'] == 2:
                if len(persons_database[new_person_index].knowledge_2) <= knowledge_caste_allowance[persons_database[new_person_index].caste][knowledge_database[knowledge_pool[chance]]['rank']]:
                    persons_database[new_person_index].knowledge_2.append(knowledge_pool[chance])
            elif knowledge_database[knowledge_pool[chance]]['rank'] == 3:
                if len(persons_database[new_person_index].knowledge_3) <= knowledge_caste_allowance[persons_database[new_person_index].caste][knowledge_database[knowledge_pool[chance]]['rank']]:
                    persons_database[new_person_index].knowledge_3.append(knowledge_pool[chance])
            del knowledge_pool[chance]
            limit -= 1
            if limit <= 0:
                break

    return persons_database


def random_mutations(persons_database, new_person_index, planet, x=2, y=4):
    count = random.randint(x, y)
    gene_pool = list(genes_database)
    for gene in gene_pool:
        limit = 10
        if gene in planet_database[planet]['fav_genes']:
            limit = 5
        elif gene in planet_database[planet]['unfav_genes']:
            limit = 20
        if genes_database[gene]['dominant'] == 1:
            limit += 10
        chance = random.randint(0, limit)
        if chance == 0:
            for gene2 in persons_database[new_person_index].genes:
                if gene2[:3] == gene[:3]:
                    index = persons_database[new_person_index].genes.index(gene2)
                    persons_database[new_person_index].genes[index] = gene
            count -= 1
        if count <= 0:
            break

    count = random.randint(x, y)
    gene_pool = list(genes_database)
    for gene in gene_pool:
        limit = 10
        if gene in planet_database[planet]['fav_genes']:
            limit = 5
        elif gene in planet_database[planet]['unfav_genes']:
            limit = 20
        if genes_database[gene]['dominant'] == 1:
            limit += 10
        chance = random.randint(0, limit)
        if chance == 0:
            for gene2 in persons_database[new_person_index].genes2:
                if gene2[:3] == gene[:3]:
                    index = persons_database[new_person_index].genes2.index(gene2)
                    persons_database[new_person_index].genes2[index] = gene
            count -= 1
        if count <= 0:
            break
    return persons_database


def person_data(person_list, persons_database, person_info=''):
    subject = persons_database[person_list]
    if subject.gender == 0:
        if subject.title == 0:
            person_info = 'Император'
        elif subject.title == 1:
            person_info = 'Герцог'
        elif subject.title == 2:
            person_info = 'Граф'
        elif subject.title == 3:
            person_info = 'Барон'
        elif subject.title == 4:
            person_info = 'Сквайр'
        elif subject.title == 5:
            person_info = ''
    elif subject.gender == 1:
        if subject.title == 0:
            person_info = 'Императрица'
        elif subject.title == 1:
            person_info = 'Герцогиня'
        elif subject.title == 2:
            person_info = 'Графиня'
        elif subject.title == 3:
            person_info = 'Баронесса'
        elif subject.title == 4:
            person_info = 'Леди'
        elif subject.title == 5:
            person_info = ''
    person_info += ' ' + subject.name
    if subject.call != '':
        if subject.call[:1] != 'I' and subject.call[:1] != 'V':
            person_info += '"'
        else:
            person_info += ' '
        person_info += subject.call
        if subject.call[:1] != 'I' and subject.call[:1] != 'V':
            person_info += '"'
    person_info += ' ' + subject.surname

    if subject.house != '':
        person_info += ', ' + subject.house

    person_info += ' @ @ Каста: '

    if subject.caste == 0:
        person_info += 'аристократы'
    elif subject.caste == 1:
        person_info += 'слуги'
    elif subject.caste == 2:
        person_info += 'пролы'
    elif subject.caste == 3:
        person_info += 'рабы'
    elif subject.caste == 4:
        person_info += 'клоны'

    person_info += ' @ @ Родная планета: ' + subject.home_planet + ' @ Пол: '

    if subject.gender == 0:
        person_info += ' мужской'
    elif subject.gender == 1:
        person_info += ' женский'

    person_info += ' @ @ Возраст: ' + str(subject.age) + ' циклов @ Здоровье: ' + str(subject.health) + '/100 @ @ '
    return person_info


def person_ava(person_list, persons_database, images, show_mode, error_text, error_counter):
    ava = pygame.Surface((300, 600), pygame.SRCALPHA)
    # ava.fill('white')
    prompt = ''
    subject = persons_database[person_list]

    # Расшифровка генома

    phenotype = {
        'hair_gene': ['D1A', ''],
        'height_gene': ['D2A', ''],
        'skin_gene': ['D4A', ''],
        'fat_gene': ['D5A', ''],
        'tit_gene': ['D6A', ''],
        'eye_gene': ['D7A', ''],
        'face_gene': ['D8A', ''],
    }

    for ph in phenotype:
        for g1 in subject.genes:
            if g1[:3] == phenotype[ph][0]:
                phenotype[ph][1] = g1[:4]
                break
        for g2 in subject.genes2:
            if g2[:3] == phenotype[ph][0]:
                if genes_database[g2[:4]]['dominant'] > genes_database[phenotype[ph][1]]['dominant']:
                    phenotype[ph][1] = g2[:4]
                    break

    # Тело
    prompt = 'bo'
    head_height = 110
    head_shift = 0
    if subject.gender == 0:
        prompt += 'ma'
    else:
        prompt += 'fe'
    if phenotype['height_gene'][1] == 'D2A0':
        prompt += 'no'
        if phenotype['fat_gene'][1] == 'D5A1':
            head_shift = - 3
        if phenotype['fat_gene'][1] == 'D5A2':
            head_height += 10
    elif phenotype['height_gene'][1] == 'D2A1':
        prompt += 'mi'
        head_height = 235
    elif phenotype['height_gene'][1] == 'D2A2':
        prompt += 'sh'
        head_height = 150
        head_shift = - 3
    elif phenotype['height_gene'][1] == 'D2A3':
        prompt += 'ta'
        head_height = 65
    elif phenotype['height_gene'][1] == 'D2A4':
        prompt += 'gi'
        head_height = 35
        if phenotype['fat_gene'][1] == 'D5A2':
            head_shift = - 5
    if phenotype['face_gene'][1] == 'D8A2':
        head_height += 5
    if subject.gender == 0:
        head_height -= 15

    # Волосы фоном
    if subject.properties['hairstyle'] == '1':
        prompt_ = 'hb'
        if subject.gender == 1:
            prompt_ += 'fe'
            if phenotype['hair_gene'][1] == 'D1A5':
                prompt_ = ''
            elif phenotype['hair_gene'][1] == 'D1A0':
                prompt_ += 'wh'
            elif phenotype['hair_gene'][1] == 'D1A1':
                prompt_ += 'ye'
            elif phenotype['hair_gene'][1] == 'D1A2':
                prompt_ += 'bl'
            elif phenotype['hair_gene'][1] == 'D1A3':
                prompt_ += 'br'
            elif phenotype['hair_gene'][1] == 'D1A4':
                prompt_ += 're'
            if prompt_ != '':
                prompt_ += '1'
                file = pygame.image.load("images/avatars/hair/" + prompt_ + ".png").convert_alpha()
                ava.blit(file, (101 + head_shift, head_height))

    # Фигура
    breast_height = 90
    breast_width = 0
    if phenotype['fat_gene'][1] == 'D5A0':
        prompt += 'no'
        if phenotype['height_gene'][1] == 'D2A1':
            breast_width -= 5
    elif phenotype['fat_gene'][1] == 'D5A1':
        prompt += 'tn'
        breast_height += 5
        breast_width -= 5
    elif phenotype['fat_gene'][1] == 'D5A2':
        prompt += 'tk'
        breast_height += 10
        if phenotype['height_gene'][1] == 'D2A4':
            breast_width += 15
    if subject.gender == 0 and prompt[:8] != 'bomanono':
        folder = 'body_' + str(subject.caste)
    else:
        folder = 'common_body'
        if phenotype['skin_gene'][1] == 'D4A0':
            prompt += 'wh'
        elif phenotype['skin_gene'][1] == 'D4A1':
            prompt += 'ye'
        elif phenotype['skin_gene'][1] == 'D4A2':
            prompt += 'br'
        elif phenotype['skin_gene'][1] == 'D4A3':
            prompt += 'bl'
        elif phenotype['skin_gene'][1] == 'D4A4':
            prompt += 'gr'
        elif phenotype['skin_gene'][1] == 'D4A5':
            prompt += 're'
    try:
        file = pygame.image.load("images/avatars/" + folder + '/' + prompt + ".png").convert_alpha()
        ava.blit(file, (0, 0))
    except FileNotFoundError:
        error_text = "images/avatars/" + folder + '/' + prompt + ".png не обнаружен"
        error_counter = 240

    # Груди
    if subject.gender == 1:
        prompt_2 = 'br'
        if phenotype['tit_gene'][1] == 'D6A0':
            prompt_2 += 'me'
        elif phenotype['tit_gene'][1] == 'D6A1':
            prompt_2 += 'sm'
        elif phenotype['tit_gene'][1] == 'D6A2':
            if phenotype['fat_gene'][1] == 'D5A1':
                prompt_2 += 'me'
            else:
                prompt_2 += 'la'
                breast_height += 5
        prompt_2 += prompt[-2:]
        file = pygame.image.load("images/avatars/breast/" + prompt_2 + ".png").convert_alpha()
        tit = pygame.Surface((100,100), pygame.SRCALPHA)
        tit.blit(file, (0, 0))
        ava.blit(tit, (99 - breast_width, head_height + breast_height))
        second_tit = pygame.transform.flip(tit, True, False)
        ava.blit(second_tit, (99 + breast_width, head_height + breast_height))
        if (phenotype['tit_gene'][1] == 'D6A0' or phenotype['tit_gene'][1] == 'D6A2') and (phenotype['fat_gene'][1] == 'D5A1' or phenotype['height_gene'][1] == 'D2A1'):
            overlap = pygame.Surface((12, 30), pygame.SRCALPHA)
            if phenotype['skin_gene'][1] == 'D4A0':
                overlap.fill('#E3C0BC')
            elif phenotype['skin_gene'][1] == 'D4A1':
                overlap.fill('#FAEEC4')
            elif phenotype['skin_gene'][1] == 'D4A2':
                overlap.fill('#C59279')
            elif phenotype['skin_gene'][1] == 'D4A3':
                overlap.fill('#4F1D14')
            elif phenotype['skin_gene'][1] == 'D4A4':
                overlap.fill('#BED3AE')
            elif phenotype['skin_gene'][1] == 'D4A5':
                overlap.fill('#E39780')
            ava.blit(overlap, (99 + 42, head_height + breast_height + 35))
    # Пенисы
    elif prompt[:8] == 'bomanono':
        prompt_2 = 'pesm'
        # if phenotype['tit_gene'][1] == 'D6A0':
        #     prompt_2 += 'me'
        # elif phenotype['tit_gene'][1] == 'D6A1':
        #     prompt_2 += 'sm'
        # elif phenotype['tit_gene'][1] == 'D6A2':
        #     prompt_2 += 'la'
        prompt_2 += prompt[-2:]
        file = pygame.image.load("images/avatars/breast/" + prompt_2 + ".png").convert_alpha()
        ava.blit(file, (95, head_height + breast_height + 123))

    body_prompt = prompt

    # Одежда
    if show_mode != 'off':
        if body_prompt[:6] == 'bofeno' or body_prompt[:6] == 'bofesh' or body_prompt[:6] == 'bofemi' or body_prompt[:6] == 'bofemi' or body_prompt[:6] == 'bofemi' or body_prompt[:6] == 'bofeta' or body_prompt[:6] == 'bofegi' or body_prompt[:6] == 'bomano':
            if subject.school_pos == 1:
                body = 'body_school/'
            elif subject.caste == 3:
                body = 'body_3/'
            elif subject.caste == 2:
                body = 'body_2/'
            elif subject.caste == 1:
                body = 'body_1/'
            elif subject.caste == 4:
                body = 'body_4/'
            else:
                body = 'body_0/'
            if subject.home_planet == 'Саламанка' and subject.caste == 0:
                correction = '1'
            else:
                correction = ''
            try:
                file = pygame.image.load("images/avatars/" + body + body_prompt[:8] + correction + ".png").convert_alpha()
                ava.blit(file, (0, 0))
            except FileNotFoundError:
                error_text = "images/avatars/" + body + body_prompt[:8] + ".png не обнаружен"
                error_counter = 240
            # Груди
            if subject.gender == 1:
                prompt_2 = 'br'
                if phenotype['tit_gene'][1] == 'D6A0':
                    prompt_2 += 'me'
                elif phenotype['tit_gene'][1] == 'D6A1':
                    prompt_2 += 'sm'
                elif phenotype['tit_gene'][1] == 'D6A2':
                    if phenotype['fat_gene'][1] == 'D5A1':
                        prompt_2 += 'me'
                    else:
                        prompt_2 += 'la'
                        breast_height += 5
                try:
                    file = pygame.image.load("images/avatars/" + body + prompt_2 + correction + ".png").convert_alpha()
                    tit = pygame.Surface((100, 100), pygame.SRCALPHA)
                    tit.blit(file, (0, 0))
                    ava.blit(tit, (99 - breast_width, head_height + breast_height))
                    second_tit = pygame.transform.flip(tit, True, False)
                    ava.blit(second_tit, (99 + breast_width, head_height + breast_height))
                except FileNotFoundError:
                    error_text = "images/avatars/" + body + prompt_2 + correction + ".png не обнаружен"
                    error_counter = 240
            # file = pygame.image.load("images/avatars/" + body + body_prompt[:8] + "_2.png").convert_alpha()
            # ava.blit(file, (99, head_height + breast_height))

    # Лицо
    prompt = 'fa'
    if subject.gender == 1:
        prompt += 'fe'
    else:
        prompt += 'ma'
    if phenotype['skin_gene'][1] == 'D4A0':
        prompt += 'wh'
    elif phenotype['skin_gene'][1] == 'D4A1':
        prompt += 'ye'
    elif phenotype['skin_gene'][1] == 'D4A2':
        prompt += 'br'
    elif phenotype['skin_gene'][1] == 'D4A3':
        prompt += 'bl'
    elif phenotype['skin_gene'][1] == 'D4A4':
        prompt += 'gr'
    elif phenotype['skin_gene'][1] == 'D4A5':
        prompt += 're'
    if subject.gender == 1 or phenotype['face_gene'][1] == 'D8A0':
        if phenotype['face_gene'][1] == 'D8A0':
            prompt += 'a'
        elif phenotype['face_gene'][1] == 'D8A1':
            prompt += 'b'
        elif phenotype['face_gene'][1] == 'D8A2':
            prompt += 'c'
        elif phenotype['face_gene'][1] == 'D8A3':
            prompt += 'd'
    else:
        prompt += 'me1'
    if subject.gender == 1:
        # Глаза
        prompt_e = 'eyfa'
        if phenotype['eye_gene'][1] == 'D7A0':
            prompt_e += 'gr'
        elif phenotype['eye_gene'][1] == 'D7A1':
            prompt_e += 'br'
        elif phenotype['eye_gene'][1] == 'D7A2':
            prompt_e += 'ba'
        elif phenotype['eye_gene'][1] == 'D7A3':
            prompt_e += 'bl'
        elif phenotype['eye_gene'][1] == 'D7A4':
            prompt_e += 'ye'
        elif phenotype['eye_gene'][1] == 'D7A5':
            prompt_e += 're'
        file = pygame.image.load("images/avatars/face/" + prompt + ".png").convert_alpha()
        eye_file = pygame.image.load("images/avatars/face/" + prompt_e + ".png").convert_alpha()
        ava.blit(file, (101 + head_shift, head_height))
        ava.blit(eye_file, (101 + head_shift, head_height))
        lips_file = pygame.image.load("images/avatars/face/lips.png").convert_alpha()
        ava.blit(lips_file, (101 + head_shift, head_height))
    else:
        prompt_e = 'eyma'
        if phenotype['eye_gene'][1] == 'D7A0':
            prompt_e += 'gr'
        elif phenotype['eye_gene'][1] == 'D7A1':
            prompt_e += 'br'
        elif phenotype['eye_gene'][1] == 'D7A2':
            prompt_e += 'ba'
        elif phenotype['eye_gene'][1] == 'D7A3':
            prompt_e += 'bl'
        elif phenotype['eye_gene'][1] == 'D7A4':
            prompt_e += 'ye'
        elif phenotype['eye_gene'][1] == 'D7A5':
            prompt_e += 're'
        try:
            if phenotype['face_gene'][1] == 'D8A0':
                file = pygame.image.load("images/avatars/face/" + prompt + ".png").convert_alpha()
            else:
                file = pygame.image.load("images/avatars/" + prompt + ".png").convert_alpha()
            eye_file = pygame.image.load("images/avatars/face/" + prompt_e + ".png").convert_alpha()
            ava.blit(file, (99 + head_shift, head_height))
            ava.blit(eye_file, (99 + head_shift, head_height))
            lips_file = pygame.image.load("images/avatars/face/malips.png").convert_alpha()
            ava.blit(lips_file, (99 + head_shift, head_height))
        except FileNotFoundError:
            error_text = "images/avatars/" + prompt + ".png не обнаружен"
            error_counter = 240

    # Волосы
    if subject.gender == 1:
        prompt = 'hf'
        prompt += 'fe'
    elif subject.properties['hairstyle'] == '1' or subject.properties['hairstyle'] == '2':
        prompt = 'hf'
        prompt += 'ma'
    else:
        prompt = 'ha'
        prompt += 'ma'
    if phenotype['hair_gene'][1] == 'D1A5':
        prompt = ''
    elif phenotype['hair_gene'][1] == 'D1A0':
        prompt += 'wh'
    elif phenotype['hair_gene'][1] == 'D1A1':
        prompt += 'ye'
    elif phenotype['hair_gene'][1] == 'D1A2':
        prompt += 'bl'
    elif phenotype['hair_gene'][1] == 'D1A3':
        prompt += 'br'
    elif phenotype['hair_gene'][1] == 'D1A4':
        prompt += 're'
    if prompt != '':
        if subject.gender == 0 and subject.properties['hairstyle'] != '1' and subject.properties['hairstyle'] != '2':
            prompt += 'st'
            prompt += '1'
            file = pygame.image.load("images/avatars/" + prompt + ".png").convert_alpha()
        else:
            prompt += subject.properties['hairstyle']
            file = pygame.image.load("images/avatars/hair/" + prompt + ".png").convert_alpha()
        ava.blit(file, (101 + head_shift, head_height))

    return ava, error_text, error_counter

