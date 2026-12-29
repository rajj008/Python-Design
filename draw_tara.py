#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tara the tiny explorer. Keep draw_pip.py and draw_bix.py in this folder."""

import time
import turtle

import draw_pip
from draw_bix import Bix

SKIN = '#C98B62'
HAIR = '#3B2418'
JACKET = '#4E8D6E'
PACK = '#7B5EA7'
HAT = '#D9C28F'
STEPS = 1164    # number of tick() calls in this picture


class Tara(Bix):

    def start(self):
        draw_pip.TOTAL_STEPS = STEPS
        self.began = time.perf_counter()

        # Giant backpack and bedroll, behind everything
        self.box(0, -55, 270, 210, 70, PACK)
        self.box(0, 60, 230, 50, 24, '#E9C46A')

        # Legs and boots
        for x in (-38, 38):
            self.box(x, -195, 36, 70, 12, SKIN)
            self.ellipse(x, -232, 38, 20, HAIR)

        # Shorts, jacket, straps and arms
        self.box(0, -155, 130, 55, 15, '#5C677D')
        self.box(0, -90, 150, 110, 35, JACKET)
        for x in (-48, 48):
            self.box(x, -75, 18, 85, 8, PACK)
        for side in (-1, 1):
            self.ellipse(side * 88, -95, 19, 48, JACKET, tilt=side * 30)
            self.ellipse(side * 111, -137, 19, 19, SKIN)

        # Hair buns, head and fringe
        for x in (-112, 112):
            self.ellipse(x, 10, 38, 38, HAIR)
        self.ellipse(0, 50, 115, 100, SKIN)
        self.ellipse(0, 112, 100, 36, HAIR)

        # Hat
        self.box(0, 172, 160, 85, 40, HAT)
        self.ellipse(0, 135, 160, 22, HAT)
        self.box(0, 160, 160, 18, 6, '#E76F51')

        # Face
        for x in (-45, 45):
            self.eye(x, 50)
            self.ellipse(x * 1.6, 10, 18, 10, '#E8837C')
        self.box(0, 0, 46, 18, 9, '#FFFFFF')

        self.t.hideturtle()


def main():
    print('Painting Tara...')
    turtle.setup(800, 700)
    turtle.title('Tara the Explorer')
    turtle.bgcolor('#E3F2FD')
    turtle.tracer(0)
    Tara().start()
    turtle.update()
    turtle.mainloop()


if __name__ == '__main__':
    main()
