import pygame
import random
import sys
from pygame.locals import *

# Game Configuration
Frame_Speed = 30
Window_Width = 800
Window_Height = 600
Speed_Reveal = 8
Box_Size = 60
Gap_Size = 10
Box_Color = "navy blue"
HighLight_Color = "light green"
BackGround_color = "white"
Light_BackGround_color = "sky blue"

# Coding tags to learn
All_Tags = [
    'print', 'input', 'str', 'int', 'type', 'float', 'bool',
    'for', 'if', 'else', 'while', 'def', 'class', 'return',
    'import', 'try', 'except', 'complex'
]

All_Colors = [
    (255, 99, 71), (60, 179, 113), (100, 149, 237),
    (255, 215, 0), (138, 43, 226), (255, 165, 0)
]


def main():
    pygame.init()
    global Frame_Speed_Clock, DIS_PlaySurf
    Frame_Speed_Clock = pygame.time.Clock()
    DIS_PlaySurf = pygame.display.set_mode((Window_Width, Window_Height))
    pygame.display.set_caption('Learn Python Tags - Memory Game')

    level = 1
    max_level = 3
    moves = 0

    board, board_w, board_h = Randomized_Board(level)
    margin_x = (Window_Width - (board_w * (Box_Size + Gap_Size))) // 2
    margin_y = (Window_Height - (board_h * (Box_Size + Gap_Size))) // 2
    revealed = [[False] * board_h for _ in range(board_w)]
    first_selection = None

    while True:
        mouse_clicked = False
        DIS_PlaySurf.fill(BackGround_color)
        draw_board(board, revealed, board_w, board_h, margin_x, margin_y)

        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYUP and event.key == K_ESCAPE):
                pygame.quit()
                sys.exit()
            elif event.type == MOUSEBUTTONUP:
                mouse_x, mouse_y = event.pos
                mouse_clicked = True

        if mouse_clicked:
            x_box, y_box = get_box_at_pixel(mouse_x, mouse_y, board_w, board_h, margin_x, margin_y)
            if x_box is not None and not revealed[x_box][y_box]:
                reveal_box_animation(board, [(x_box, y_box)], board_w, board_h, margin_x, margin_y)
                revealed[x_box][y_box] = True

                if first_selection is None:
                    first_selection = (x_box, y_box)
                else:
                    moves += 1
                    tag1, _ = board[first_selection[0]][first_selection[1]]
                    tag2, _ = board[x_box][y_box]

                    if tag1 != tag2:
                        pygame.time.wait(1000)
                        cover_box_animation(board, [first_selection, (x_box, y_box)], board_w, board_h, margin_x, margin_y)
                        revealed[first_selection[0]][first_selection[1]] = False
                        revealed[x_box][y_box] = False
                    else:
                        if all_revealed(revealed):
                            game_won_animation(board, revealed, board_w, board_h, margin_x, margin_y)
                            save_score(level, moves)
                            if level < max_level:
                                level += 1
                            else:
                                level = 1
                            moves = 0
                            board, board_w, board_h = Randomized_Board(level)
                            margin_x = (Window_Width - (board_w * (Box_Size + Gap_Size))) // 2
                            margin_y = (Window_Height - (board_h * (Box_Size + Gap_Size))) // 2
                            revealed = [[False] * board_h for _ in range(board_w)]

                    first_selection = None

        pygame.display.update()
        Frame_Speed_Clock.tick(Frame_Speed)


def Randomized_Board(level):
    if level == 1:
        width, height = 4, 3
    elif level == 2:
        width, height = 6, 4
    else:
        width, height = 8, 6

    pairs = (width * height) // 2
    tags = All_Tags[:pairs] * 2
    random.shuffle(tags)
    icons = [(tag, random.choice(All_Colors)) for tag in tags]
    board = [[icons.pop() for _ in range(height)] for _ in range(width)]
    return board, width, height


def get_box_at_pixel(x, y, w, h, margin_x, margin_y):
    for i in range(w):
        for j in range(h):
            left, top = i * (Box_Size + Gap_Size) + margin_x, j * (Box_Size + Gap_Size) + margin_y
            rect = pygame.Rect(left, top, Box_Size, Box_Size)
            if rect.collidepoint(x, y):
                return i, j
    return None, None


def draw_board(board, revealed, w, h, margin_x, margin_y):
    for x in range(w):
        for y in range(h):
            left, top = x * (Box_Size + Gap_Size) + margin_x, y * (Box_Size + Gap_Size) + margin_y
            if revealed[x][y]:
                draw_tag(board[x][y][0], board[x][y][1], left, top)
            else:
                pygame.draw.rect(DIS_PlaySurf, Box_Color, (left, top, Box_Size, Box_Size))


def draw_tag(tag, color, left, top):
    font = pygame.font.Font(None, 30)
    text = font.render(tag, True, color)
    text_rect = text.get_rect(center=(left + Box_Size // 2, top + Box_Size // 2))
    DIS_PlaySurf.blit(text, text_rect)


def reveal_box_animation(board, boxes, w, h, margin_x, margin_y):
    for i in range(Box_Size, -Speed_Reveal - 1, -Speed_Reveal):
        for x, y in boxes:
            left, top = x * (Box_Size + Gap_Size) + margin_x, y * (Box_Size + Gap_Size) + margin_y
            pygame.draw.rect(DIS_PlaySurf, BackGround_color, (left, top, Box_Size, Box_Size))
            draw_tag(board[x][y][0], board[x][y][1], left, top)
        pygame.display.update()
        Frame_Speed_Clock.tick(Frame_Speed)


def cover_box_animation(board, boxes, w, h, margin_x, margin_y):
    for i in range(0, Box_Size + Speed_Reveal, Speed_Reveal):
        for x, y in boxes:
            left, top = x * (Box_Size + Gap_Size) + margin_x, y * (Box_Size + Gap_Size) + margin_y
            pygame.draw.rect(DIS_PlaySurf, Box_Color, (left, top, Box_Size, Box_Size))
        pygame.display.update()
        Frame_Speed_Clock.tick(Frame_Speed)


def game_won_animation(board, revealed, w, h, margin_x, margin_y):
    for _ in range(6):
        DIS_PlaySurf.fill(Light_BackGround_color)
        draw_board(board, revealed, w, h, margin_x, margin_y)
        pygame.display.update()
        pygame.time.wait(300)
        DIS_PlaySurf.fill(BackGround_color)
        draw_board(board, revealed, w, h, margin_x, margin_y)
        pygame.display.update()
        pygame.time.wait(300)


def all_revealed(revealed):
    return all(all(row) for row in revealed)


def save_score(level, moves):
    filename = "scores.txt"
    try:
        with open(filename, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        lines = []

    scores = {}
    for line in lines:
        lv, mv = line.strip().split(":")
        scores[int(lv)] = int(mv)

    if level not in scores or moves < scores[level]:
        scores[level] = moves
        with open(filename, "w") as f:
            for lv in sorted(scores):
                f.write(f"{lv}:{scores[lv]}\n")


if __name__ == '__main__':
    main()
