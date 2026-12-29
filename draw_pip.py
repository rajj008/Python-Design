#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pip the sprout sprite, an original cartoon drawn with turtle."""

import math
import time
import turtle

OUTLINE = '#2F4A45'
SKIN = '#A8E6CF'
BELLY = '#F1FFF4'
LEAF = '#5DBB63'
BLUSH = '#FF9EAA'

DRAW_SECONDS = 10    # how long the whole drawing takes
TOTAL_STEPS = 890    # number of tick() calls in this picture


class Pip:

    def __init__(self):
        self.t = turtle.Turtle()
        self.t.pensize(3)
        self.t.speed(0)
        self.t.pencolor(OUTLINE)
        self.steps = 0
        self.began = 0

    def tick(self):
        """Show the latest stroke, then wait until it is time for the next."""
        self.steps += 1
        turtle.update()
        due = self.began + DRAW_SECONDS * self.steps / TOTAL_STEPS
        time.sleep(max(0, due - time.perf_counter()))

    def noTrace_goto(self, x, y):
        self.t.penup()
        self.t.goto(x, y)
        self.t.pendown()

    def shape(self, points, color):
        """Draw a filled, closed shape through a list of points."""
        self.noTrace_goto(*points[0])
        self.t.fillcolor(color)
        self.t.begin_fill()
        for p in points[1:] + points[:1]:
            self.t.goto(p)
            self.tick()
        self.t.end_fill()

    def ellipse(self, x, y, rx, ry, color, tilt=0):
        c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
        points = []
        for i in range(48):
            a = 2 * math.pi * i / 48
            px, py = rx * math.cos(a), ry * math.sin(a)
            points.append((x + px * c - py * s, y + px * s + py * c))
        self.shape(points, color)

    def tail(self):
        self.ellipse(135, -105, 65, 28, SKIN, tilt=35)
        self.ellipse(185, -68, 30, 17, LEAF, tilt=50)

    def feet(self):
        self.ellipse(-70, -185, 48, 26, SKIN)
        self.ellipse(70, -185, 48, 26, SKIN)

    def body(self):
        self.ellipse(0, -90, 115, 105, SKIN)
        self.ellipse(0, -112, 72, 68, BELLY)

    def arms(self):
        self.ellipse(-112, -80, 25, 52, SKIN, tilt=-35)
        self.ellipse(112, -80, 25, 52, SKIN, tilt=35)

    def head(self):
        # Droopy ears first, so the head overlaps them
        self.ellipse(-150, 55, 38, 85, SKIN, tilt=-40)
        self.ellipse(150, 55, 38, 85, SKIN, tilt=40)
        self.ellipse(0, 70, 155, 118, SKIN)

    def sprout(self):
        t = self.t
        self.noTrace_goto(0, 186)
        t.pensize(8)
        t.pencolor(LEAF)
        t.seth(100)
        t.circle(-90, 35)
        self.tick()
        top_x, top_y = t.position()
        t.pensize(3)
        t.pencolor(OUTLINE)
        self.ellipse(top_x - 35, top_y + 10, 42, 20, LEAF, tilt=-20)
        self.ellipse(top_x + 35, top_y + 18, 42, 20, LEAF, tilt=30)

    def eye(self, x, y):
        self.ellipse(x, y, 27, 34, '#2B2B2B')
        self.t.penup()
        for dx, dy, size in ((8, 12, 20), (-9, -13, 9)):
            self.t.goto(x + dx, y + dy)
            self.t.dot(size, 'white')
            self.tick()

    def face(self):
        t = self.t
        self.eye(-62, 75)
        self.eye(62, 75)
        self.ellipse(-102, 30, 26, 15, BLUSH)
        self.ellipse(102, 30, 26, 15, BLUSH)

        # Open smile
        smile = [(28 * math.cos(math.radians(a)),
                  40 + 32 * math.sin(math.radians(a)))
                 for a in range(180, 361, 10)]
        self.shape(smile, '#8C2F39')
        self.ellipse(0, 17, 13, 7, '#F28482')

        # Tiny nose
        self.noTrace_goto(-5, 57)
        t.goto(0, 53)
        self.tick()
        t.goto(5, 57)
        self.tick()

    def start(self):
        self.began = time.perf_counter()
        # Order matters: back layers first
        self.tail()
        self.feet()
        self.body()
        self.arms()
        self.head()
        self.sprout()
        self.face()
        self.t.hideturtle()


def main():
    print('Painting Pip...')
    turtle.setup(800, 700)
    turtle.title('Pip the Sprout')
    turtle.bgcolor('#FFF8E7')
    turtle.tracer(0)          # tick() refreshes the screen
    Pip().start()
    turtle.update()
    turtle.mainloop()


if __name__ == '__main__':
    main()
