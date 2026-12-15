import random

from functions_generators import person_generator


def new_game(game_state, game_settings, persons_database, planet_database, houses_database):

    persons_database = person_generator(persons_database, 'Иден', 0, 0, 0, 1)
    for p in range(100):
        chance = random.randint(0, 1)
        if chance == 0:
            persons_database = person_generator(persons_database, 'Иден', random.randint(1, 4), random.randint(12, 35))
        else:
            persons_database = person_generator(persons_database, 'Саламанка', random.randint(1, 4), random.randint(12, 35))
    persons_database = person_generator(persons_database, 'Иден', random.randint(0, 4), random.randint(18, 90), '', '', 1)
    persons_database = person_generator(persons_database, 'Иден', random.randint(0, 4), random.randint(18, 90), '', '', random.randint(1, 2))
    persons_database = person_generator(persons_database, 'Саламанка', random.randint(0, 4), random.randint(18, 90), '', '', 1)
    persons_database = person_generator(persons_database, 'Саламанка', 0, random.randint(18, 90), '', '', random.randint(1, 2))

    game_state['current_mode'] = 'general_interface'

    return game_state, game_settings, persons_database, planet_database, houses_database

