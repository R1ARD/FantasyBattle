import random
from tkinter import *

import os


# os.system('file.mp3')

def hit(field, n):
    if (n >= len(field)):
        n = 0
    # elif (n)
    field[n][0] -= dmg
    print(n, field[n])
    if (field[n][0] <= 0):
        field[n][4] = False


def gui(hp, max_hp, mp, max_mp, gold, armor, dmg, health_potions, mana_potions, shield):
    # GUI
    holst.create_rectangle(0, 320, 1000, 380, width=5, fill='darkgrey')

    holst.create_line(20, 370, 30, 360, fill='black', width=3)  # sword
    holst.create_line(20, 355, 40, 370, fill='black', width=3)  # sword
    holst.create_polygon((25, 357), (30, 360), (50, 330), fill='silver', outline='', width=1)  # sword
    holst.create_polygon((35, 365), (30, 360), (50, 330), fill='grey', outline='', width=1)  # sword
    holst.create_text(90, 350, text=dmg, font='arial 30')

    holst.create_oval(170, 330, 210, 370, fill='brown4', outline='brown', width=4)  # shield
    holst.create_oval(180, 340, 200, 360, fill='silver', outline='grey', width=2)  # shield1
    holst.create_text(230, 350, text=armor, font='arial 30')

    holst.create_rectangle(785, 325, 795, 360, outline='', fill='lightblue')  # mpp2
    holst.create_oval(770, 340, 810, 370, fill='lightblue', outline='', )  # mpp
    holst.create_oval(780, 345, 800, 365, fill='blue', outline='')  # mpp1
    holst.create_text(830, 350, text=mana_potions, font='arial 30')

    holst.create_rectangle(885, 325, 895, 360, outline='', fill='lightblue')  # hpp2
    holst.create_oval(870, 340, 910, 370, fill='lightblue', outline='', )  # hpp
    holst.create_oval(880, 345, 900, 365, fill='red', outline='')  # hpp1
    holst.create_text(930, 350, text=health_potions, font='arial 30')

    holst.create_oval(575, 330, 610, 370, fill='gold', outline='yellow4', width=2)  # gold
    holst.create_oval(585, 340, 600, 360, fill='yellow', outline='yellow4', width=2)  # gold1
    holst.create_text(630, 350, text=gold, font='arial 30')

    # healthBar
    holst.create_rectangle(0, 380, 1000, 440, width=5, fill='pink')
    long = (100 - hp // (max_hp // 100)) * 10
    holst.create_rectangle(0, 380, 1000 - long, 440, width=5, fill='red')
    holst.create_text(500, 410, text=str(hp) + '/' + str(max_hp), font='arial 30', fill='white')

    # manabar
    holst.create_rectangle(0, 440, 1000, 500, width=5, fill='lightblue')
    long = (100 - mp // (max_mp // 100)) * 10
    holst.create_rectangle(0, 440, 1000 - long, 500, width=5, fill='blue')
    holst.create_text(500, 470, text=str(mp) + '/' + str(max_mp), font='arial 30', fill='white')

    holst.update()


def draw_ghost(i, long):
    holst.create_polygon((40 + i, 220), (60 + i, 110), (110 + i, 100), (155 + i, 111), (175 + i, 215), (140 + i, 220),
                         (135 + i, 200), (125 + i, 200), (120 + i, 220), (95 + i, 220), (85 + i, 200), (80 + i, 200),
                         (70 + i, 220), fill='cyan', outline='blue', width=5, smooth=1)  # body
    if (long <= 50):
        holst.create_polygon((110 + i, 150), (75 + i, 150), (75 + i, 130), (90 + i, 130), (90 + i, 115), (110 + i, 115),
                             fill='blue', outline='lightblue', width=5, smooth=1)  # body
    if (long <= 25):
        holst.create_polygon((120 + i, 150), (120 + i, 120), (130 + i, 120), (140 + i, 130), (150 + i, 130),
                             (150 + i, 150), fill='blue', outline='lightblue', width=5, smooth=1)  # body


def draw_golem(i, long):
    holst.create_oval(30 + i, 215, 90 + i, 250, fill='orange', outline='darkorange', width=5)  # elg2
    holst.create_oval(110 + i, 210, 170 + i, 250, fill='orange', outline='darkorange', width=5)  # leg1

    if (long <= 50):
        holst.create_oval(10 + i, 160, 50 + i, 200, fill='orange', outline='darkorange', width=5)  # arm1
        holst.create_oval(0 + i, 175, 20 + i, 205, fill='orange', outline='darkorange', width=5)  # arm12

    holst.create_oval(45 + i, 130, 160 + i, 225, fill='orange', outline='darkorange', width=5)  # body
    if (long <= 25):
        holst.create_rectangle(110 + i, 160, 130 + i, 185, fill='lightgrey', outline='grey',
                               width=3)  # КОГДА ОНА АКТИВНА СВИТЮФ
    holst.create_oval(55 + i, 175, 150 + i, 215, fill='orange', outline='darkorange', width=5)  # face

    holst.create_oval(72 + i, 144, 84 + i, 156, fill='black', outline='white', width=2)  # eye1
    holst.create_oval(119 + i, 144, 131 + i, 156, fill='black', outline='white', width=2)  # eye1

    if (long <= 75):
        holst.create_oval(150 + i, 160, 200 + i, 200, fill='orange', outline='darkorange', width=5)  # arm1
        holst.create_oval(180 + i, 170, 210 + i, 215, fill='orange', outline='darkorange', width=5)  # arm12


def draw_goblin(i, long):
    if (long <= 75):
        holst.create_line(130 + i, 155, 150 + i, 185, fill='darkgreen', width=5)  # arm1
        holst.create_line(147 + i, 185, 170 + i, 160, fill='darkgreen', width=5)  # arm11
        holst.create_line(170 + i, 170, 171 + i, 160, fill='black', width=3)  # sword
        holst.create_line(160 + i, 160, 180 + i, 160, fill='black', width=3)  # sword
        holst.create_polygon((165 + i, 160), (170 + i, 115), (170 + i, 160), fill='silver', outline='',
                             width=1)  # sword
        holst.create_polygon((175 + i, 160), (170 + i, 115), (170 + i, 160), fill='grey', outline='', width=1)  # sword

    if (long <= 50):
        holst.create_line(85 + i, 155, 60 + i, 175, fill='darkgreen', width=5)  # arm2
        holst.create_oval(10 + i, 140, 70 + i, 200, fill='brown', outline='brown4', width=2)  # shield
        holst.create_oval(25 + i, 155, 55 + i, 185, fill='silver', outline='grey', width=2)  # shield1

    holst.create_line(90 + i, 198, 70 + i, 225, fill='darkgreen', width=5)  # leg1
    holst.create_line(70 + i, 223, 85 + i, 250, fill='darkgreen', width=5)  # leg11
    holst.create_line(75 + i, 250, 88 + i, 250, fill='darkgreen', width=5)  # leg11

    holst.create_line(120 + i, 200, 133 + i, 222, fill='darkgreen', width=5)  # leg2
    holst.create_line(133 + i, 220, 125 + i, 245, fill='darkgreen', width=5)  # leg12
    holst.create_line(120 + i, 245, 135 + i, 245, fill='darkgreen', width=5)  # leg12

    holst.create_polygon((85 + i, 123), (70 + i, 100), (88 + i, 113), fill='green', outline='darkgreen',
                         width=2)  # ear1
    holst.create_polygon((127 + i, 112), (145 + i, 95), (130 + i, 122), fill='green', outline='darkgreen',
                         width=2)  # ear2

    holst.create_polygon((75 + i, 135), (135 + i, 135), (135 + i, 205), (75 + i, 205), fill='green',
                         outline='darkgreen', width=2, smooth=1)  # body

    holst.create_oval(80 + i, 95, 130 + i, 140, fill='green', outline='darkgreen', width=2)  # head
    holst.create_oval(90 + i, 117, 96 + i, 122, fill='red', outline='darkred')  # eye1
    holst.create_oval(115 + i, 116, 121 + i, 122, fill='red', outline='darkred')  # eye2

    holst.create_line(100 + i, 120, 107 + i, 135, fill='darkgreen', width=1)  # nose
    holst.create_line(114 + i, 120, 107 + i, 135, fill='darkgreen', width=1)  # nose1
    holst.create_line(101 + i, 134, 114 + i, 135, fill='darkgreen', width=1)  # mouth


# game
level = 1
game = True
inBattle = True
# inShop
field = []
# win

# shop
damage_price = 100
armor_price = 150
health_price = 200
mana_price = 200
# player

max_hp = 1000
hp = 1000
max_mp = 500
mp = 500
gold = 0
armor = 1
dmg = 100
mana_potions = 1
health_potions = 1

shield = 1
#
# monsters

'''
0 - hp
1 - damage
2 - spec
3 - max hp
4 - isAlive
'''
'''
0 - goblin [150, 100, 1]
1 - ghost [ 100, 200, 2]
2 - golem [ 300, 50, 3]
'''
# MENU

choose = int(input('1 - Новая игра \n2 - Продолжить\n3 - Выход\n'))
if (choose == 1):
    name = str(input("Введите имя персонажа: "))
elif (choose == 2):
    temp = []
    with open('saves.txt', 'r') as file:
        text = file.readlines()
        for i in range(len(text)):
            temp.append(text[i].split('$'))
            print(i + 1, temp[i][0])
    choose = int(input("Какого персонажа выбрать?: "))
    choose -= 1
    hp = int(temp[choose][1])
    max_hp = int(temp[choose][2])
    mp = int(temp[choose][3])
    max_mp = int(temp[choose][4])
    gold = int(temp[choose][5])
    armor = int(temp[choose][6])
    dmg = int(temp[choose][7])
    health_potions = int(temp[choose][8])
    mana_potions = int(temp[choose][9])
elif (choose == 3):
    game = False

#
root = Tk()
root.title("game")
root.geometry("1000x500")

holst = Canvas(root, bg='white', width=1000, height=500)
holst.pack()

while (game):
    win = False
    inShop = True
    kolvo = 5#random.randint(2, 5)
    for i in range(kolvo):
        field.append([])
        vrag = random.randint(0, 2)
        if (vrag == 0):
            field[i] = [200, 100, 1, 200, True]
        elif (vrag == 1):
            field[i] = [100, 200, 2, 100, True]
        else:
            field[i] = [300, 50, 3, 300, True]
        field[i][0] *= level
        field[i][3] = field[i][0]
        field[i][1] *= level

        gui(hp, max_hp, mp, max_mp, gold, armor, dmg, health_potions, mana_potions, shield)

    while (inBattle):
        # break
        holst.create_rectangle(0, 0, 1000, 150, fill='lightblue', outline='')
        holst.create_rectangle(0, 150, 1000, 320, fill='lightgreen', outline='')
        for i in range(len(field)):
            print(i + 1, field[i])
            holst.create_oval(50 + i * 200,230, 150 + i * 200,  260,fill = 'palegreen4', outline = '')
            holst.create_text(100 + i * 200, 270, text=i + 1, font='arial 20')

            long = 100 - field[i][0] / (field[i][3] / 100)
            # print(long)
            if (field[i][2] == 1):
                draw_goblin(i * 200, long)
            elif (field[i][2] == 2):
                draw_ghost(i * 200, long)
            else:
                draw_golem(i * 200, long)

            holst.create_rectangle(47 + i * 200, 45, 153 + i * 200, 65, outline='', fill='darkgrey')
            holst.create_rectangle(50 + i * 200, 50, 150 + i * 200 - long, 60, outline='', fill='red')
            holst.create_text(100 + i * 200, 55, text=field[i][0], fill='white')

        holst.update()
        #
        # break
        #
        print('hp\t', hp, '/', max_hp)
        print('mp\t', mp, '/', max_mp)
        print('gold\t', gold)
        print('armor\t', armor)
        print('dmg\t', dmg)
        print('h_potions\t', health_potions)
        print('m_potions\t', mana_potions)

        choose = int(input('1 - атака \n2 - защита\n3 - магия\n4 - Выпить зелье здоровья\n5 - Выпить зелье маны\n'))
        if (choose == 1):
            attack = int(input())
            hit(field, attack - 1)
        elif (choose == 2):
            shield = 2
        elif (choose == 3):
            choose = int(input('1 - Метеор \n2 - Шаровая молния\n3 - Ледяные копья\n'))
            if (mp - 100 < 0):
                print("!!!НЕДОСТАТОЧНО МАНЫ!!!")
            else:
                mp -= 100
                if (choose == 1):
                    attack = int(input())

                    hit(field, attack - 1)
                    if (len(field) > 1):
                        hit(field, attack)
                    if (len(field) > 2):
                        hit(field, attack - 2)
                elif (choose == 2):
                    hit(field, random.randint(0, len(field) - 1))
                    hit(field, random.randint(0, len(field) - 1))
                    hit(field, random.randint(0, len(field) - 1))
                elif (choose == 3):
                    attack = int(input())
                    attack -= 1
                    hit(field, attack)
                    if (len(field) > 2):
                        hit(field, attack - 2)
                    if (len(field) > 4):
                        hit(field, attack - 4)
        elif (choose == 4):
            if (health_potions > 0):
                if (hp + 50 <= max_hp):
                    hp += 50 * level
                else:
                    hp = max_hp
                health_potions -= 1
            else:
                print("!!!НЕДОСТАТОЧНО ЗЕЛИЙ ЛЕЧЕНИЯ!!!")
        elif (choose == 5):
            if (mana_potions > 0):
                if (mp + 50 <= max_mp):
                    mp += 50 * level
                else:
                    mp = max_mp
                    mana_potions -= 1
            else:
                print("!!!НЕДОСТАТОЧНО ЗЕЛИЙ МАНЫ!!!")
        j = 0
        while (j < len(field)):
            if (field == []):
                break
            if (field[j][4] == False):
                field.pop(j)
                j = 0
                # print(field)
                continue
            j += 1
        if (field == []):
            win = True
            gold += kolvo * level * 100
            break  # WIN
        print(field)
        for i in range(len(field)):
            print('Вам нанесли', (field[i][1] - armor * 50 * 1 / 2) // shield, "урона")
            hp -= (field[i][1] - armor * 50 * 1 // 2) // shield
            if (hp <= 0):
                inBattle = False
                break
                # DEFEAT
        shield = 1

        gui(hp, max_hp, mp, max_mp, gold, armor, dmg, health_potions, mana_potions, shield)

    if (win == False):
        print('СМЭРТЬ')
        break
    hp = max_hp
    mp = max_mp
    level += 1
    while (inShop):
        print('1 - Улучшить меч\t', damage_price * level, sep='')
        print('2 - Улучшить доспех\t', armor_price * level, sep='')
        print('3 - Улучшить HP\t', health_price * level, sep='')
        print('4 - Улучшить MP\t', mana_price * level, sep='')
        print('5 - Купить зелье HP\t', health_price * level * 1 // 2, sep='')
        print('6 - Купить зелье MP\t', mana_price * level * 1 // 2, sep='')
        print('7 - КУПИТЬ АВТОМАТ\t282228')
        print('8 - Выйти из магазина')
        print('9 - Выйти из игры', sep='')
        print('0 - Сохранить игру', sep='')
        print('Ваше золото:\t', gold, sep='')
        choose = int(input())
        if (choose == 1):
            if (gold >= damage_price * level):
                dmg += 100
                gold -= damage_price * level
            else:
                print("!!!Недостаточно денег!!!")
        elif (choose == 2):
            if (gold >= armor_price * level):
                armor += 1
                gold -= armor_price * level
            else:
                print("!!!Недостаточно денег!!!")
        elif (choose == 3):
            if (gold >= health_price * level):
                max_hp += 100
                hp = max_mp
                gold -= health_price * level
            else:
                print("!!!Недостаточно денег!!!")
        elif (choose == 4):
            if (gold >= mana_price * level):
                max_mp += 100
                mp = max_mp
                gold -= mana_price * level
            else:
                print("!!!Недостаточно денег!!!")
        elif (choose == 5):
            if (gold >= 282228):
                health_potions += 1
                gold -= health_price * level * 1 // 2
            else:
                print("!!!Недостаточно денег!!!")
        elif (choose == 6):
            if (gold >= 282228):
                mana_potions += 1
                gold -= mana_price * level * 1 // 2
            else:
                print("!!!Недостаточно денег!!!")
        elif (choose == 7):
            if (gold >= 282228):
                print('ВЕДЬМАК 3 ДАЛИ АВТОМАТ')
                dmg += 1000000
                gold -= 282228
            else:
                print("!!!Недостаточно денег!!!")
        if (choose == 8):
            inShop = False
        if (choose == 9):
            inShop = False
            game = False
        if (choose == 0):
            with open('saves.txt', 'a') as fl:
                print(name, hp, max_hp, mp, max_mp, gold, armor, dmg, health_potions, mana_potions, sep='$', file=fl)
        if (choose == 228):
            gold += 100000000
        gui(hp, max_hp, mp, max_mp, gold, armor, dmg, health_potions, mana_potions, shield)
    # game = False
print("GAME OVER")
holst.mainloop()
