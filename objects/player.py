from tkinter import Canvas, PhotoImage
from configs import SCREEN_WIDTH, SCREEN_HEIGHT

class Player:
    def __init__(self, canvas:Canvas, initial_sprite: PhotoImage):
        self.canvas = canvas
        print(self.canvas.winfo_width())
        self.player = canvas.create_image(-SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, image=initial_sprite)
    def get(self):
        return self.player
    def move(self, x, y):
        self.canvas.move(self.player, x, y)
    def change_sprite(self, img):
        self.canvas.itemconfig(self.player, image=img)