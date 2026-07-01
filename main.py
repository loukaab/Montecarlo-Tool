import random as rd
import pygame as py

dim = 720

py.init()
screen = py.display.set_mode((dim, dim))
py.display.set_caption("Let's get that area (with statistics)!")

running = True
while running:
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False
            py.quit()

    screen.fill('grey')
    py.display.flip()
