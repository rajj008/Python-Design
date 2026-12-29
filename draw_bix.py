#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bix the little robot. Keep draw_pip.py in the same folder."""

import math
import time
import turtle

import draw_pip

draw_pip.TOTAL_STEPS = 1027    # number of tick() calls in this picture

METAL = '#8FB8DE'
DARK = '#34495E'
SCREEN = '#1F2D3A'
GLOW = '#7CF5E0'
ORANGE = '#F4A261'


class Bix(draw_pip.Pip):
    """Reuses the drawing helpers from Pip."""

    def box(self, x, y, w, h, r, color):
        """Rounded rectangle centred on (x, y) with corner radius r."""
        points = []
        corners = ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for sx, sy, start in corners:
            cx = x + sx * (w / 2 - r)
            cy = y + sy * (h / 2 - r)
            for i in range(10):
                a = math.radians(start + i * 10)
                points.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        self.shape(points, color)

    def start(self):
        self.began = time.perf_counter()

        # Wheels
        for x in (-60, 60):
            self.ellipse(x, -210, 42, 42, DARK)
            self.ellipse(x, -210, 17, 17, METAL)

        # Body, chest panel and lights
        self.box(0, -105, 190, 160, 35, METAL)
        self.box(0, -100, 130, 75, 18, '#EAF4FF')
        for x, color in ((-35, '#E76F51'), (0, '#FFD166'), (35, '#76C893')):
            self.ellipse(x, -100, 13, 13, color)

        # Arms and hands
        for side in (-1, 1):
            self.ellipse(side * 122, -100, 20, 55, DARK, tilt=side * 30)
            self.ellipse(side * 150, -148, 24, 24, ORANGE)

        # Neck, antenna and ears
        self.box(0, -15, 60, 40, 8, DARK)
        self.box(0, 182, 12, 60, 5, DARK)
        self.ellipse(0, 230, 22, 22, ORANGE)
        for x in (-145, 145):
            self.ellipse(x, 75, 24, 40, ORANGE)

        # Head and face screen
        self.box(0, 75, 270, 170, 55, METAL)
        self.box(0, 75, 210, 115, 35, SCREEN)
        for x in (-50, 50):
            self.ellipse(x, 90, 19, 25, GLOW)
        smile = [(30 * math.cos(math.radians(a)),
                  55 + 22 * math.sin(math.radians(a)))
                 for a in range(180, 361, 10)]
        self.shape(smile, GLOW)

        self.t.hideturtle()


def main():
    print('Building Bix...')
    turtle.setup(800, 700)
    turtle.title('Bix the Robot')
    turtle.bgcolor('#FFF1E6')
    turtle.tracer(0)
    Bix().start()
    turtle.update()
    turtle.mainloop()


if __name__ == '__main__':
    main()
