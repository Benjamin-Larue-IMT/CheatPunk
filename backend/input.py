from importlib import resources
import json
from lxml import html
from math import sqrt
from pynput import keyboard as kb
from pynput import mouse as m
import pyperclip
from time import sleep


def get_page_code():
    mouse = m.Controller()
    keyboard = kb.Controller()
    (x, y) = mouse.position
    sleep(0.25)
    mouse.position = (1, 100)
    mouse.press(m.Button.left)
    mouse.release(m.Button.left)
    sleep(0.5)
    with keyboard.pressed(kb.Key.ctrl):
        with keyboard.pressed(kb.Key.shift):
            keyboard.press('c')
            keyboard.release('c')
    sleep(1)
    with keyboard.pressed(kb.Key.ctrl):
        keyboard.press('c')
        keyboard.release('c')
    sleep(1)
    with keyboard.pressed(kb.Key.ctrl):
        with keyboard.pressed(kb.Key.shift):
            keyboard.press('i')
            keyboard.release('i')
    sleep(0.25)
    mouse.position = (x,y)
    p = pyperclip.paste()
    page_code = resources.files("backend").joinpath("page_code.html")
    with open(page_code, "w", encoding = "utf-8-sig") as f:
        f.write(p)

def get_var_page(root):
    for script in root.iter("script"):
        if script.text != None and "var _page" in script.text:
            str_var_page = script.text
            a = 0
            while str_var_page[a] != "=":
                a += 1
            while str_var_page[a+1] == " ":
                a += 1
            b = 1
            while str_var_page[-b] != ";":
                b += 1
            var_page = json.loads(str_var_page[a+1:-b])
    return var_page

def get_click_answers():
    answers = []
    page_code = resources.files("backend").joinpath("page_code.html")
    tree = html.parse(page_code)
    root = tree.getroot()
    var_page = get_var_page(root)
    sequence = []
    for element in var_page["data"]["quiz"]["answers"]:
        sequence.append(element["bubble"]["id"])
    order = {}
    i = 0
    for div in root.iter("div"):
        if div.get("class") == "answer-bubble active":
            order[div.get("data-id")] = i
            i += 1
    for element in sequence:
        answers.append(order[element])
    map = None
    return answers, map

def get_fill_answers():
    answers = []
    page_code = resources.files("backend").joinpath("page_code.html")
    tree = html.parse(page_code)
    root = tree.getroot()
    var_page = get_var_page(root)
    sequence = []
    for element in var_page["data"]["quiz"]["answers"]:
        sequence.append(element["id"])
    order = {}
    i = 0
    for div in root.iter("div"):
        if div.get("class") == "map-answer map-active-answer":
            order[div.get("data-id")] = i
            i += 1
    for element in sequence:
        answers.append(order[element])
    map = max(answers)
    return answers, map

def get_multiple_answers():
    answers = []
    page_code = resources.files("backend").joinpath("page_code.html")
    tree = html.parse(page_code)
    root = tree.getroot()
    var_page = get_var_page(root)
    corrects = []
    for element in var_page["data"]["quiz"]["answers"]:
        corrects.append(element["correct"])
    nb_question = 1
    for div in root.iter("div"):
        if div.get("class") is not None and "question " in div.get("class"):
            line = str(nb_question) + ".\t"
            for div_bis in div.iter("div"):
                if div_bis.get("class") == "choice-button active":
                    if div_bis.get("data-choice") in corrects:
                        line += "✅"
                    else:
                        line += "❌"
            answers.append(line)
            nb_question += 1
    return answers

def get_sudden_answers():
    answers = []
    nb_col = 1
    order = {}
    page_code = resources.files("backend").joinpath("page_code.html")
    tree = html.parse(page_code)
    root = tree.getroot()
    for style in root.iter("style"):
        try:
            nb_col = int(style.text.split("repeat(")[1][0])
        except Exception:
            ...
    if nb_col == 1:
        for div in root.iter("div"):
            try:
                nb_col = int(div.get("style").split("repeat(")[1][0])
            except Exception:
                ...
    for div in root.iter("div"):
        if div.get("class") == "grid-item active":
            order[div.get("data-id")] = ""
    var_page = get_var_page(root)
    for element in var_page["data"]["quiz"]["answers"]:
        order[element["id"]] = "✅"
    for element in var_page["data"]["quiz"]["incorrect"]:
        order[element["id"]] = "❌"
    line = ""
    for i, key in enumerate(order.keys()):
        line += order[key]
        if i%nb_col == nb_col-1:
            answers.append(line)
            line = ""
    if line != "":
        answers.append(line)
    return answers

def get_points_answers():
    answers = []
    nb_col = 1
    order = {}
    page_code = resources.files("backend").joinpath("page_code.html")
    tree = html.parse(page_code)
    root = tree.getroot()
    for style in root.iter("style"):
        try:
            nb_col = int(style.text.split("repeat(")[1][0])
        except Exception:
            ...
    if nb_col == 1:
        for div in root.iter("div"):
            try:
                nb_col = int(div.get("style").split("repeat(")[1][0])
            except Exception:
                ...
    for div in root.iter("div"):
        if div.get("class") == "grid-item":
            order[div.get("data-id")] = ""
    var_page = get_var_page(root)
    nb_clicks = var_page["data"]["quiz"]["numClicks"]
    max_points = [(element["id"], element["points"]) for element in var_page["data"]["quiz"]["answers"]]
    while len(max_points) > nb_clicks:
        max_points.remove(min(max_points, key=lambda x: x[1]))
    for element in var_page["data"]["quiz"]["answers"]:
        if element["id"] in [points[0] for points in max_points]:
            order[element["id"]] = "✅"
        else:
            order[element["id"]] = "❌"
    line = ""
    for i, key in enumerate(order.keys()):
        line += order[key]
        if i%nb_col == nb_col-1:
            answers.append(line)
            line = ""
    if line != "":
        answers.append(line)
    return answers

def get_tile_answers():
    answers = []
    page_code = resources.files("backend").joinpath("page_code.html")
    tree = html.parse(page_code)
    root = tree.getroot()
    var_page = get_var_page(root)
    nb_question = 0
    for element in var_page["data"]["quiz"]["questions"]:
        nb_question += 1
        tiles = ""
        for tile in element["tiles"]:
            if tile["sel"] == True:
                tiles += "✅"
            else:
                tiles += "❌"
        lines = [str(nb_question) + ".\t"] + ["\t" for _ in range(4)]
        n = len(tiles)
        i = int(sqrt(n))
        j = n//i
        line = 0
        for k, tile in enumerate(tiles):
            lines[line] += tile
            if k%i == i-1:
                line += 1
        if i != j:
            for l in range(5):
                lines[l] += "\t"
            line = 0
            for k, tile in enumerate(tiles):
                lines[line] += tile
                if k%j == j-1:
                    line += 1
        answers += lines
    return answers

def get_text_answers():
    answers = []
    page_code = resources.files("backend").joinpath("page_code.html")
    tree = html.parse(page_code)
    root = tree.getroot()
    var_page = get_var_page(root)
    if "passage" in var_page["data"].keys():
        answers.append(var_page["data"]["passage"]["passage"])
        typing = True
        return answers, typing
    for element in var_page["data"]["quiz"]["answers"]:
        if "typeins" in element.keys():
            answers.append("!" + element["typeins"][0]["val"])
        else:
            display = element["display"]
            if "{" in display:
                l = display.split("{")
                answer = ""
                for part in l[1:]:
                    answer += part.split("}")[0]
                answers.append(answer)
            else:
                answers.append(display)
    typing = False
    return answers, typing

def get_word_answers():
    answers = []
    page_code = resources.files("backend").joinpath("page_code.html")
    tree = html.parse(page_code)
    root = tree.getroot()
    var_page = get_var_page(root)
    for element in var_page["data"]["puzzle"]["words"]:
        answers.append(var_page["data"]["puzzle"]["words"][element]["norm"])
    return answers
