import pynput.keyboard as kb
import pynput.mouse as m
from time import sleep


def click_on_page():
    mouse = m.Controller()
    (x, y) = mouse.position
    sleep(0.25)
    mouse.position = (1, 100)
    mouse.press(m.Button.left)
    mouse.release(m.Button.left)
    mouse.position = (x, y)

def arrange(part):
    res = ""
    while len(part) > 0:
        s = part[0]
        part = part[1:]
        if s == "[":
            choices = ""
            while s != "]":
                s = part[0]
                part = part[1:]
                if s != "]":
                    choices += s
            if choices[0] == "^":
                a = ""
                for b in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789":
                    if b not in choices and a == "":
                        a = b
                res += a
            else:
                res += choices[0]
        elif s not in "^$+*?":
            res += s
    return res

def divide(parts, structure):
    i = 0
    divide_list = []
    n = len(structure)
    while i < n:
        s = structure[i]
        if s == "|":
            structure = structure[:i]
            parts = parts[:i+1]
            i += n
        elif s == "(":
            start = i
            c = 1
            while c != 0:
                i += 1
                if structure[i] == "(":
                    c += 1
                elif structure[i] == ")":
                    c -= 1
            end = i
            divide_list.append((start, end))
        i += 1
    res = parts[0]
    for (start, end) in divide_list:  
        res += divide(parts[start+1:end+1], structure[start+1: end])
        res += parts[end+1]
    return res
    
def convert_typeins(answer):
    parts = []
    structure = ""
    ch = ""
    for s in answer:
        if s in "(|)":
            if "[" not in ch or ("[" in ch and "]" in ch):
                parts.append(ch)
                ch = ""
                structure += s
        else:
            ch += s
    parts.append(ch)
    for i, part in enumerate(parts):
        parts[i] = arrange(part)
    res = divide(parts, structure)
    return res

def click_answers(answers, dones, map):
    click_on_page()
    keyboard = kb.Controller()
    for answer in answers[:100]:
        nb_moves = answer
        if len(answers) == len(set(answers)):
            for done in dones:
                if done < answer:
                    nb_moves -= 1
        for _ in range(nb_moves):
            keyboard.press(kb.Key.down)
            keyboard.release(kb.Key.down)
            sleep(0.001)
        keyboard.press(kb.Key.enter)
        keyboard.release(kb.Key.enter)
        sleep(0.0025)
        dones.append(answer)
        for _ in range(nb_moves):
            keyboard.press(kb.Key.up)
            keyboard.release(kb.Key.up)
            sleep(0.001)
        if map is not None and answer == map:
            keyboard.press(kb.Key.down)
            keyboard.release(kb.Key.down)
            sleep(0.001)
    return answers[100:], dones

def init_click_answers(answers, dones, map):
    click_on_page()
    keyboard = kb.Controller()
    keyboard.press(kb.Key.down)
    keyboard.release(kb.Key.down)
    sleep(0.0025)
    with keyboard.pressed(kb.Key.ctrl):
        with keyboard.pressed(kb.Key.shift):
            keyboard.press('s')
            keyboard.release('s')
    sleep(0.5)
    return click_answers(answers, dones, map)

def write_answers(answers, typing):
    click_on_page()
    keyboard = kb.Controller()
    cursed_typeins = ""
    for answer in answers[:100]:
        if answer[0] == "!":
            try:
                answer = convert_typeins(answer[1:])
            except Exception:
                cursed_typeins += "\n" + answer
        for symbole in answer:
                keyboard.press(symbole)
                keyboard.release(symbole)
                sleep(0.0025)
        if typing is not True:
            for _ in range(len(answer)):
                keyboard.press(kb.Key.backspace)
                keyboard.release(kb.Key.backspace)
                sleep(0.001)
    return answers[100:], cursed_typeins

def init_write_answers(answers, typing):
    if typing:
        mouse = m.Controller()
        (x, y) = mouse.position
        sleep(0.25)
        mouse.position = (50, 400)
        mouse.press(m.Button.left)
        mouse.release(m.Button.left)
        sleep(0.25)
        mouse.position = (x, y)
    else:
        click_on_page()
        keyboard = kb.Controller()
        with keyboard.pressed(kb.Key.ctrl):
            with keyboard.pressed(kb.Key.shift):
                keyboard.press('s')
                keyboard.release('s')
        sleep(0.5)
    return write_answers(answers, typing)