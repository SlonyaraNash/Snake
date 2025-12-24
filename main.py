# А) Игра “Змейка”
# Б) Написанием программы занимались Щеглов Егор, Черников Андрей. Дата завершения работы :01.08.2023
# В) Модуль игры змейки на Python представляет собой программу, которая позволяет пользователю играть в классическую игру
# змейку. Модуль содержит функции для управления змейкой, обработки пользовательского ввода, генерации случайных позиций
# для фруктов и стен, а также отображения графического интерфейса игры.
# Г) В программе присутсвуют алгоритмы: движения змеи и её столкновение с яйцами , управления змеёй, сбора яиц,
# обнаружениея столкнвений, записи максимального счёта,отображении всех предметов и игрового поля
# Д) Словарь данных для параметров приведён ниже в самой программе
# Е) Имена подпрограмм вызывающих модулей:main, initialize_pygame, initialize_game_state, get_events, update_game_state,
# check_key_presses, move_snake, check_collisions, check_apple_collisions, initialize_new_game, perform_shutdown
# Ж) Имен подпрограмм вызываемых модулей в программе нет
# З) 1. список кортежей с координатами каждого сегмента змейки 2. кортеж с координатами фрукта 3. список кортежей с координатами
# каждой стены 4. переменная для хранения текущего количества съеденных фруктов 5. булевая переменная для отслеживания состояния игры
# И) 1. ширина игрового экрана 2. высота игрового экрана 3. размер одной ячейки на игровом поле 4. название игры 5. цвет фона игрового экрана
# 6. цвет змейки 7. цвет фрукта 8. цвет стены 9. скорость игры
# К) Ввод-вывод в игре "Змейка" связан с отображением игрового поля на экране, обработкой нажатий клавиш для управления
# змейкой и отображением текущего счета игрока.


    # библиотека предназначенная для разработки компьютерных игр и мультимедийных приложений.
import pygame
    # предоставляет доступ к некоторым переменным и функциям, связанным с интерпретатором Python,
    # такими как пути поиска модулей, аргументы командной строки и т.д.
import sys
    # предоставляет функции для генерации случайных чисел и выбора случайных элементов из последовательностей.
import random

    # создаём параметры мира и змеи
    # ширина и высота окна игры
WIDTH, HEIGHT = (1400, 800)
    # параметры,от которых зависит размер змейки и яиц
BLOCK_SIZE = 30
BLOCKK_SIZE = 35
    # количество пар границ
WALL_BLOCKS = 2
    # название файла с иконкой змеи
SNAKE_ICON = "snake_logo.png"
    # название игры
GAME_TITLE = "Snake"
    # начальная скорость змейки
INITIAL_GAME_SPEED = 10.0
    # коэффицент увеличения скорости змейки
SPEED_CHANGE = 0.25
    # начальная длина змейки
INITIAL_SNAKE_LENGTH = 3
    # количество яиц на игровом поле
INITIAL_APPLES = 5
    # параметры,от которых зависит размер змейки и яиц
SIZE_X = WIDTH // BLOCK_SIZE - WALL_BLOCKS * 2
SIZE_Y = HEIGHT // BLOCK_SIZE - WALL_BLOCKS * 2
    # радиус головы змеи
SNAKE_RADIUS = BLOCK_SIZE // 5
    # радиус яиц
APPLE_RADIUS = int(BLOCK_SIZE // 2.5)
    # размер глаз змеи
EYE_SIZE = BLOCK_SIZE // 7
    # размер шрифта текста
FONT_SIZE = int(WALL_BLOCKS * BLOCK_SIZE * 0.75)
    # цвет игрового поля
BACKGROUND_COLOR = (0, 0, 0)
    # цвет туловища змеи
SNAKE_COLOR = (31, 191, 31)
    # цвет глаз змейки
EYE_COLOR = (0, 0, 0)
    # цвет яйца
APPLE_COLOR = (255, 255, 255)
    # цвет границ игрового поля
WALL_COLOR = (31, 31, 31)
    # цвет текста
TEXT_COLOR = (255, 255, 255)

pygame.init()

pygame.mixer.music.load("everlasting_summer_01 - Everlasting Summer.mp3")
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.05)


def main():
    screen, clock = initialize_pygame()
    game_state = initialize_game_state()
    while game_state["program_running"]:
        clock.tick(game_state["game_speed"])
        events = get_events()
        update_game_state(events, game_state)
        update_screen(screen, game_state)
    perform_shutdown()

    # создает окно игры, устанавливает иконку и заголовок окна, создает объект часов для отслеживания времени


def initialize_pygame():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    icon = pygame.image.load(SNAKE_ICON)
    pygame.display.set_icon(icon)
    pygame.display.set_caption(GAME_TITLE)
    clock = pygame.time.Clock()
    return screen, clock

    # инициализирует начальное состояние игры, включая флаги запуска игры, паузы, скорости, счета и максимального счета


def initialize_game_state():
    game_state = {
        "program_running": True,
        "game_running": False,
        "game_paused": False,
        "game_speed": INITIAL_GAME_SPEED,
        "score": 0,
        "max_score": 0
    }
    return game_state

    # обрабатывает действия,которые произошли в игре, когда игрок нажимал клавиши


def get_events():
    events = []
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            events.append("quit")
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                events.append("up")
            elif event.key == pygame.K_DOWN:
                events.append("down")
            elif event.key == pygame.K_LEFT:
                events.append("left")
            elif event.key == pygame.K_RIGHT:
                events.append("right")
            elif event.key == pygame.K_SPACE:
                events.append("space")
            elif event.key == pygame.K_RETURN:
                events.append("enter")
            elif event.key == pygame.K_ESCAPE:
                events.append("escape")
    return events

    # перемещает змею и проверяет столкновения с объектами в игре


def update_game_state(events, game_state):
    check_key_presses(events, game_state)
    if game_state["game_running"] and not game_state["game_paused"]:
        move_snake(game_state)
        check_collisions(game_state)
        check_apple_collisions(game_state)

        # обрабатывает, какая клавиша нажата, и изменяет состояние игры в соответствии с ними


def check_key_presses(events, game_state):
    if "quit" in events:
        game_state["program_running"] = False
    elif not game_state["game_running"]:
        if "escape" in events:
            game_state["program_running"] = False
        elif "enter" in events:
            initialize_new_game(game_state)
            game_state["game_running"] = True
    elif game_state["game_paused"]:
        if "escape" in events:
            game_state["game_running"] = False
        elif "space" in events:
            game_state["game_paused"] = False
    elif game_state["game_running"] and not game_state["game_paused"]:
        # Проверка на противоположное направление перед изменением направления змеи
        if "escape" in events or "space" in events:
            game_state["game_paused"] = True
        if "up" in events and game_state["direction"] != (0, 1):
            game_state["direction"] = (0, -1)
        elif "down" in events and game_state["direction"] != (0, -1):
            game_state["direction"] = (0, 1)
        elif "left" in events and game_state["direction"] != (1, 0):
            game_state["direction"] = (-1, 0)
        elif "right" in events and game_state["direction"] != (-1, 0):
            game_state["direction"] = (1, 0)

            # перемещает змею на одну клетку в заданном направлении


def move_snake(game_state):
    x = game_state["snake"][0][0] + game_state["direction"][0]
    y = game_state["snake"][0][1] + game_state["direction"][1]
    game_state["snake"].insert(0, (x, y))

    # проверяет столкновения змеи с границами поля или с самой собой


def check_collisions(game_state):
    x, y = game_state["snake"][0]
    if (
            x < 0 or y < 0 or x >= SIZE_X or y >= SIZE_Y or
            len(game_state["snake"]) > len(set(game_state["snake"]))
    ):
        game_state["game_running"] = False

        # проверяет столкновения змеи с яйцами


def check_apple_collisions(game_state):
    apples_eaten = 0
    for apple in game_state["apples"]:
        if apple == game_state["snake"][0]:
            game_state["apples"].remove(apple)
            place_apples(1, game_state)
            game_state["score"] += 1
            update_max_score(game_state)
            apples_eaten += 1
            game_state["game_speed"] = float(game_state["game_speed"] + SPEED_CHANGE)
    if apples_eaten == 0:
        game_state["snake"].pop()

        # обновляет максимальный счет игрока, если текущий счет больше максимального


def update_max_score(game_state):
    if game_state["score"] > game_state["max_score"]:
        game_state["max_score"] = game_state["score"]

        # инициализирует начальное состояние игры, создает змею и яйца на поле, устанавливает направление
        # движения змеи, очки и скорость игры


def initialize_new_game(game_state):
    game_state["snake"] = []
    place_snake(INITIAL_SNAKE_LENGTH, game_state)
    game_state["apples"] = []
    place_apples(INITIAL_APPLES, game_state)
    game_state["direction"] = (1, 0)
    game_state["game_paused"] = False
    game_state["score"] = 0
    game_state["game_speed"] = INITIAL_GAME_SPEED

    # размещает змею на поле в начальной позиции


def place_snake(length, game_state):
    x = SIZE_X // 2
    y = SIZE_Y // 2
    game_state["snake"].append((x, y))
    for i in range(1, length):
        game_state["snake"].append((x - i, y))

        # размещает яйца на поле в случайных местах


def place_apples(apples, game_state):
    for i in range(apples):
        x = random.randint(0, SIZE_X - 1)
        y = random.randint(0, SIZE_Y - 1)
        while (x, y) in game_state["apples"] or (x, y) in game_state["snake"]:
            x = random.randint(0, SIZE_X - 1)
            y = random.randint(0, SIZE_Y - 1)
        game_state["apples"].append((x, y))

        # обновляет экран игры, отображая змею, яйца, стены, счет и максимальный счет игрока


def update_screen(screen, game_state):
    screen.fill(BACKGROUND_COLOR)
    if not game_state["game_running"]:
        print_new_game_message(screen)
    elif game_state["game_paused"]:
        print_game_paused_message(screen)
    else:
        draw_apples(screen, game_state["apples"])
        draw_snake(screen, game_state["snake"], game_state["direction"])
    draw_walls(screen)
    print_score(screen, game_state["score"])
    print_max_score(screen, game_state["max_score"])
    pygame.display.flip()

    # выводит сообщение о начале новой игры


def print_new_game_message(screen):
    font = pygame.font.SysFont("Courier New", FONT_SIZE - 12, bold=True)
    text5 = font.render("Правила: необходимо управлять змейкой, кушать яйца и получать", True, TEXT_COLOR)
    text6 = font.render("за это очки. Игра закочится, если змейка ударится в стену или", True, TEXT_COLOR)
    text7 = font.render("съест свой хвост", True, TEXT_COLOR)
    text1 = font.render("Управление стрелочками вверх, вниз, влево, вправо", True, TEXT_COLOR)
    text2 = font.render("Нажмите ENTER, чтобы начать новую игру ", True, TEXT_COLOR)
    text3 = font.render("Нажмите SPACE, чтобы уйти на паузу во время игры", True, TEXT_COLOR)
    text4 = font.render("Нажмите ESCAPE для выхода", True, TEXT_COLOR)
    text_rect5 = text5.get_rect()
    text_rect6 = text6.get_rect()
    text_rect7 = text7.get_rect()
    text_rect1 = text1.get_rect()
    text_rect2 = text2.get_rect()
    text_rect3 = text3.get_rect()
    text_rect4 = text4.get_rect()
    text_rect5.center = (WIDTH // 2, HEIGHT // 3.38 - FONT_SIZE // 2)
    text_rect6.center = (WIDTH // 2, HEIGHT // 2.9 - FONT_SIZE // 2)
    text_rect7.center = (WIDTH // 2, HEIGHT // 2.55 - FONT_SIZE // 2)
    text_rect1.center = (WIDTH // 2, HEIGHT // 2.26 - FONT_SIZE // 2)
    text_rect2.center = (WIDTH // 2 + 15, HEIGHT // 2 - FONT_SIZE // 2)
    text_rect3.center = (WIDTH // 2 - 5, HEIGHT // 2 + FONT_SIZE // 2)
    text_rect4.center = (WIDTH // 2 - 5, HEIGHT // 1.81 + FONT_SIZE // 2)
    screen.blit(text5, text_rect5)
    screen.blit(text6, text_rect6)
    screen.blit(text7, text_rect7)
    screen.blit(text1, text_rect1)
    screen.blit(text2, text_rect2)
    screen.blit(text3, text_rect3)
    screen.blit(text4, text_rect4)

    # выводит сообщение о приостановке игры и инструкции по управлению


def print_game_paused_message(screen):
    font = pygame.font.SysFont("Courier New", FONT_SIZE, bold=True)
    text1 = font.render("Нажмите SPACE для продолжения ", True, TEXT_COLOR)
    text2 = font.render("Нажмите ESCAPE, чтобы начать новую игру ", True, TEXT_COLOR)
    text_rect1 = text1.get_rect()
    text_rect2 = text2.get_rect()
    text_rect1.center = (WIDTH // 2, HEIGHT // 2 - FONT_SIZE // 2)
    text_rect2.center = (WIDTH // 2, HEIGHT // 2 + FONT_SIZE // 2)
    screen.blit(text1, text_rect1)
    screen.blit(text2, text_rect2)

    # отображает яйца на экране


def draw_apples(screen, apples):
    for apple in apples:
        x = apple[0] * BLOCK_SIZE + WALL_BLOCKS * BLOCK_SIZE
        y = apple[1] * BLOCK_SIZE + WALL_BLOCKS * BLOCK_SIZE
        rect = ((x, y), (25, 30))
        pygame.draw.ellipse(screen, APPLE_COLOR, rect)

        # отображает змею на экране


def draw_snake(screen, snake, direction):
    for segment in snake:
        x = segment[0] * BLOCK_SIZE + WALL_BLOCKS * BLOCK_SIZE
        y = segment[1] * BLOCK_SIZE + WALL_BLOCKS * BLOCK_SIZE
        rect = ((x, y), (BLOCK_SIZE, BLOCK_SIZE))
        pygame.draw.rect(screen, SNAKE_COLOR, rect, border_radius=SNAKE_RADIUS)
    draw_snake_eyes(screen, snake[0], direction)

    # отображает глаза змеи на экране


def draw_snake_eyes(screen, head, direction):
    wall_size = WALL_BLOCKS * BLOCK_SIZE
    eye_offset = BLOCK_SIZE // 4
    x, y = direction[0], direction[1]
    if x == -1 or y == - 1:
        cord_x = head[0] * BLOCK_SIZE + wall_size + eye_offset
        cord_y = head[1] * BLOCK_SIZE + wall_size + eye_offset
        center = (cord_x, cord_y)
        pygame.draw.circle(screen, EYE_COLOR, center, EYE_SIZE)
    if x == -1 or y == 1:
        cord_x = head[0] * BLOCK_SIZE + wall_size + eye_offset
        cord_y = head[1] * BLOCK_SIZE + wall_size + (BLOCK_SIZE - eye_offset)
        center = (cord_x, cord_y)
        pygame.draw.circle(screen, EYE_COLOR, center, EYE_SIZE)
    if x == 1 or y == -1:
        cord_x = head[0] * BLOCK_SIZE + wall_size + (BLOCK_SIZE - eye_offset)
        cord_y = head[1] * BLOCK_SIZE + wall_size + eye_offset
        center = (cord_x, cord_y)
        pygame.draw.circle(screen, EYE_COLOR, center, EYE_SIZE)
    if x == 1 or y == 1:
        cord_x = head[0] * BLOCK_SIZE + wall_size + (BLOCK_SIZE - eye_offset)
        cord_y = head[1] * BLOCK_SIZE + wall_size + (BLOCK_SIZE - eye_offset)
        center = (cord_x, cord_y)
        pygame.draw.circle(screen, EYE_COLOR, center, EYE_SIZE)

        # отображает стены на экране


def draw_walls(screen):
    wall_size = WALL_BLOCKS * BLOCK_SIZE
    pygame.draw.rect(screen, WALL_COLOR, ((0, 0), (WIDTH, wall_size)))
    pygame.draw.rect(screen, WALL_COLOR, ((0, 0), (wall_size, HEIGHT)))
    pygame.draw.rect(screen, WALL_COLOR, ((0, HEIGHT - wall_size), (WIDTH, HEIGHT)))
    pygame.draw.rect(screen, WALL_COLOR, ((WIDTH - wall_size, 0), (WIDTH, HEIGHT)))

    # отображает текущий счет на экране


def print_score(screen, score):
    wall_size = WALL_BLOCKS * BLOCK_SIZE
    font = pygame.font.SysFont("Courier New", FONT_SIZE, bold=True)
    text = font.render("Счёт: " + str(score), True, TEXT_COLOR)
    text_rect = text.get_rect()
    text_rect.midleft = (wall_size, wall_size // 2)
    screen.blit(text, text_rect)

    # отображает максимальный счет на экране


def print_max_score(screen, score):
    wall_size = WALL_BLOCKS * BLOCK_SIZE
    font = pygame.font.SysFont("Courier New", FONT_SIZE, bold=True)
    text = font.render("Рекорд: " + str(score), True, TEXT_COLOR)
    text_rect = text.get_rect()
    text_rect.midright = (WIDTH - wall_size, wall_size // 2)
    screen.blit(text, text_rect)

    # завершает работу игры


def perform_shutdown():
    pygame.quit()
    sys.exit()


main()