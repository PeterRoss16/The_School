
class Person:
    name = ''
    type = ''
    call = ''
    surname = ''
    house = ''
    home_planet = ''
    title = 5   # 0 - император, 1 - герцог, 2 - граф, 3 - барон, 4 - сквайр, 5 - нет титула
    caste = 0   # 0 - аристократ, 1 - слуга, 2 - прол, 3 - раб, 4 - клон
    gender = 0  # 0 - мужской, 1 - женский
    school_pos = 0  # 0 - вне Школы, 1 - ученик
    age = 0
    state = 1   # 0 - мертв, 1 - жив
    health = 100
    will = 100
    intellect = 100
    charisma = 100
    relations = {}
    parents = []
    spouses = []
    concubines = []
    children = []
    genes = []
    genes2 = []
    implants = []
    properties = {}
    knowledge_0 = {}
    knowledge_1 = []
    knowledge_2 = []
    knowledge_3 = []

    def __init__(self):
        self.relations = {}
        self.parents = []
        self.spouses = []
        self.concubines = []
        self.children = []
        self.genes = []
        self.genes2 = []
        self.implants = []
        self.properties = {
            'hairstyle': 0,
        }
        self.knowledge_0 = {}
        self.knowledge_1 = []
        self.knowledge_2 = []
        self.knowledge_3 = []