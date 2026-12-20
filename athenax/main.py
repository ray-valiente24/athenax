from datetime import datetime as dt
import tkinter as tk
import time as t
import math
import argparse

__version__ = "1.0.0"

# Custom Commands

def cli():
    parser = argparse.ArgumentParser(prog="athenax")
    parser.add_argument(
        "-version",
        "--version",
        action="version",
        version=f"athenax {__version__}",
    )
    parser.parse_args()


# Basic Functions

def hello():
    print("Hello World!")

def raw_print(text):
    print(text, end='')

def numput(prompt=""):
    return float(input(prompt))

def love(loved_one):
    print(f"I love you, {loved_one}.")

# Calendar Functions

def date():
    print(dt.now().strftime("%d-%m-%Y"))

def time():
    print(dt.now().strftime("%H:%M:%S"))

# Utility Functions

def bar(length, symbol):
    print(symbol * length)

def window(height, length, name):
    win = tk.Tk()
    win.geometry(f"{length}x{height}")
    win.title(name)
    win.resizable(False, False)
    win.mainloop()

def timer(seconds):
    while seconds > 0:
        t.sleep(1)
        seconds -= 1

def reverse_text(text):
    return text[::-1]

# Shape Functions

class shape:

    def triangle(self, height):
        n = height
        for i in range(1, n + 1):
            print(' ' * (n - i) + '* ' * i)
    
    def inverted_triangle(self, size):
        for i in range(size - 1, 0, -1):
            print(" " * (size - i) + "* " * i)
    
    def right_triangle(self, rows):
        for i in range(1, rows + 1):
            print("* " * i)

    def inverted_right_triangle(self, rows):
        for i in range(rows, 0, -1):
            print("* " * i)
    
    def left_triangle(self, num):
        for i in range(1, num + 1):
            print("  " * (num - i) + "* " * i)
    
    def inverted_left_triangle(self, num):
        for i in range(num, 0, -1):
            print("  " * (num - i) + "* " * i)
    
    def diamond(self, num):
        # Top half
        for i in range(1, num + 1):
            print(" " * (num - i) + "* " * i)

        # Bottom half
        for i in range(num - 1, 0, -1):
            print(" " * (num - i) + "* " * i)

    def square(self, num):
        for i in range(num):
            print("* " * num)

    def rectangle(self, height, length):
        for i in range(height):
            for j in range(length):
                print("* ", end='')
            print()
    
    def circle(self, radius):
        aspect_ratio_correction = 2.0
        for y in range(-radius, radius + 1):
            for x in range(int(-radius * aspect_ratio_correction), int(radius * aspect_ratio_correction) + 1):
                dist = math.sqrt((x / aspect_ratio_correction)**2 + y**2)
                
                if dist < radius + 0.5:
                    print("*", end="")
                else:
                    print(" ", end="")
            print()
    
    def hollow_circle(self, radius):
        aspect_ratio_correction = 2.0 
        for y in range(-radius, radius + 1):
            for x in range(int(-radius * aspect_ratio_correction), int(radius * aspect_ratio_correction) + 1):
                dist = math.sqrt((x / aspect_ratio_correction)**2 + y**2)
                
                if radius - 0.5 < dist < radius + 0.5:
                    print("*", end="")
                else:
                    print(" ", end="")
            print()

    def heart(self):
        for row  in range(6):
            for col in range(7):
                if (row == 0 and col%3 != 0) or (row == 1 and col%3 == 0) or (row-col == 2) or (row+col == 8):
                    print("*", end="")
                else:
                    print(" ", end="")
            print()

# Easter Eggs

def iloveyou(name):
    print(f"I love you, {name}.")

# EOF