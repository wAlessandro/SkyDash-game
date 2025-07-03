from tkinter import Canvas, PhotoImage
from configs import *
import random
class Background:
    def __init__(self, canvas:Canvas, img: PhotoImage):
        self.canvas = canvas
        self.img = img
        self.background = self.canvas.create_image(0, 0, image=img)
    def get(self):
        return self.background
    def animate(self, speed):
        if self.canvas.coords(self.background)[0] <= -self.img.width() / 2 + self.canvas.winfo_width():
            self.canvas.moveto(self.background, 0, -self.canvas.winfo_height())
        else:
            self.canvas.move(self.background, -speed, 0)



class ScnarieCloud:
    def __init__(self, canvas:Canvas, img: PhotoImage):
        self.canvas = canvas
        self.img = img
        self.sc_item = self.canvas.create_image(-SCREEN_WIDTH / 2, random.randrange(1, SCREEN_HEIGHT), image=img)
    def animate(self, speed):
        self.canvas.move(self.sc_item, speed, 0)