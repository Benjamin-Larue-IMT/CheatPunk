from backend import input, output
import tkinter as tk


class Frontend:

    def __init__(self, window):
        self.window = window
        self.answers = []
        self.decreasing = []
        self.to_print = []
        self.cursed_typeins = ""
        self.dones = []
        self.map = None
        self.typing = False
        self.text = ""
        self.config = "vxxxxxxxxxxxxx"
        self.update()

    def f0(self):
        input.get_page_code()
        self.answers = []
        self.decreasing = []
        self.to_print = []
        self.cursed_typeins = ""
        self.dones = []
        self.map = None
        self.typing = False
        self.text = ""
        self.config = "vvvvvvvvvxxxxx"
        self.update()

    def f1(self):
        self.answers, self.map = input.get_click_answers()
        self.config = "vxxxxxxxxvxxxx"
        self.update()

    def f2(self):
        self.answers, self.map = input.get_fill_answers()
        self.config = "vxxxxxxxxvxxxx"
        self.update()

    def f3(self):
        self.answers = input.get_multiple_answers()
        self.config = "vxxxxxxxxxxvxx"
        self.update()

    def f4(self):
        self.answers = input.get_tile_answers()
        self.config = "vxxxxxxxxxxvxx"
        self.update()

    def f5(self):
        self.answers = input.get_sudden_answers()
        self.config = "vxxxxxxxxxxvxx"
        self.update()

    def f6(self):
        self.answers = input.get_points_answers()
        self.config = "vxxxxxxxxxxvxx"
        self.update()

    def f7(self):
        self.answers, self.typing = input.get_text_answers()
        self.config = "vxxxxxxxxxxvvx"
        self.update()

    def f9(self):
        self.decreasing = [answer for answer in self.answers]
        self.decreasing, self.dones = output.init_click_answers(self.decreasing, self.dones, self.map)
        self.config = "vxxxxxxxxxvxxx"
        self.update()

    def f10(self):
        if len(self.decreasing) == 0:
            self.decreasing = [answer for answer in self.answers]
        self.decreasing, self.dones = output.click_answers(self.decreasing, self.dones, self.map)
        self.config = "vxxxxxxxxxvxxx"
        self.update()

    def f11(self):
        if len(self.to_print) == 0:
            self.to_print = [answer for answer in self.answers]
        self.text = ""
        lines = []
        while len(lines) < 20 and len(self.to_print) > 0:
            if len(self.to_print[0]) > 20:
                lines.append(self.to_print[0][:20])
                self.to_print[0] = self.to_print[0][20:]
            else:
                lines.append(self.to_print.pop(0))
        self.text += "\n".join(lines)
        self.update()

    def f12(self):
        self.decreasing = [answer for answer in self.answers]
        self.decreasing, self.cursed_typeins = output.init_write_answers(self.decreasing, self.typing)
        if self.cursed_typeins != "":
            self.text = "CheatPunk failed to decypher the following typeins :" + self.cursed_typeins
        self.config = "vxxxxxxxxxxvxv"
        self.update()

    def f13(self):
        if len(self.decreasing) == 0:
            self.decreasing = [answer for answer in self.answers]
        self.decreasing, self.cursed_typeins = output.write_answers(self.decreasing, self.typing)
        if self.cursed_typeins != "":
            self.text = "CheatPunk failed to decypher the following typeins :" + self.cursed_typeins
        self.config = "vxxxxxxxxxxvxv"
        self.update()

    def activation(self, config):
        if config == "v":
            return {
                "state": tk.NORMAL,
                "bg": "green"
            }
        else:
            return {
                "state": tk.DISABLED,
                "bg": "red"
            }

    def update(self):
        for widget in self.window.winfo_children():
            widget.destroy()
        l = tk.Label(
            self.window,
            text = self.text,
            justify = "left",
            anchor = "center",
            bg = "white",
            fg = "black",
            font = ("Arial", 16),
            )
        l.place(
            width = 500,
            height = 500,
            x = 0,
            y = 250
        )
        common_options = {
            "fg": "white",
            "font": ("Arial", 9, "bold"),
            "activeforeground": "black",
            "activebackground": "yellow"
        }
        b0 = tk.Button(
            self.window, 
            command = self.f0, 
            **self.activation(self.config[0]), 
            text = "get page code", 
            **common_options
            )
        b0.place(
            width = 250, 
            height = 50, 
            x = 0, 
            y = 0
            )    
        b1 = tk.Button(
            self.window, 
            command = self.f1, 
            **self.activation(self.config[1]), 
            text = "get Click Quiz\nanswers", 
            **common_options
            )
        b1.place(
            width = 125, 
            height = 50, 
            x = 0, 
            y = 50
            )
        b2 = tk.Button(
            self.window, 
            command = self.f2, 
            **self.activation(self.config[2]), 
            text = "get Fill in the\nMap answers", 
            **common_options
            )
        b2.place(
            width = 125, 
            height = 50, 
            x = 125, 
            y = 50
            )
        b3 = tk.Button(
            self.window, 
            command = self.f3, 
            **self.activation(self.config[3]),
            text = "get Multiple\nChoice answers", 
            **common_options
            )
        b3.place(
            width = 125, 
            height = 50, 
            x = 0, 
            y = 100
            )
        b4 = tk.Button(
            self.window, 
            command = self.f4,
            **self.activation(self.config[4]), 
            text = "get Tile\nSelect answers", 
            **common_options
            )
        b4.place(
            width = 125, 
            height = 50, 
            x = 125, 
            y = 100
            )
        b5 = tk.Button(
            self.window, 
            command = self.f5, 
            **self.activation(self.config[5]), 
            text = "get Sudden\nDeath answers", 
            **common_options
            )
        b5.place(
            width = 125, 
            height = 50, 
            x = 0, 
            y = 150
            )
        b6 = tk.Button(
            self.window, 
            command = self.f6, 
            **self.activation(self.config[6]), 
            text = "get Points\nanswers", 
            **common_options
            )
        b6.place(
            width = 125, 
            height = 50, 
            x = 125, 
            y = 150
            )
        b7 = tk.Button(
            self.window, 
            command = self.f7, 
            **self.activation(self.config[7]), 
            text = "get Picture/Text/Typing\nSpeed Test answers", 
            **common_options
            )
        b7.place(
            width = 250, 
            height = 50, 
            x = 0, 
            y = 200
            )
        b9 = tk.Button(
            self.window, 
            command = self.f9, 
            **self.activation(self.config[9]), 
            text = "begin\nclicking answers", 
            **common_options
            )
        b9.place(
            width = 125, 
            height = 100, 
            x = 250, 
            y = 0
            )
        b10 = tk.Button(
            self.window, 
            command = self.f10, 
            **self.activation(self.config[10]), 
            text = "continue\nclicking answers", 
            **common_options
            )
        b10.place(
            width = 125, 
            height = 100, 
            x = 375, 
            y = 0
            )
        b11 = tk.Button(
            self.window, 
            command = self.f11, 
            **self.activation(self.config[11]), 
            text = "print part\nof answers", 
            **common_options
            )
        b11.place(
            width = 250, 
            height = 50, 
            x = 250, 
            y = 100
            )
        b12 = tk.Button(
            self.window, 
            command = self.f12, 
            **self.activation(self.config[12]), 
            text = "begin writing\nanswers", 
            **common_options
            )
        b12.place(
            width = 125, 
            height = 100, 
            x = 250, 
            y = 150
            )
        b13 = tk.Button(
            self.window, 
            command = self.f13, 
            **self.activation(self.config[13]), 
            text = "continue writing\nanswers", 
            **common_options
            )
        b13.place(
            width = 125, 
            height = 100, 
            x = 375, 
            y = 150
            )

window = tk.Tk()
window.geometry("500x750+1028+0")

f = Frontend(window)

tk.mainloop()