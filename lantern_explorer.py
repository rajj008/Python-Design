from turtle import *


# Jump without drawing a line
def my_goto(x, y):
    penup()
    goto(x, y)
    pendown()


# Filled shape from a list of corner points
def shape_fill(color_name, points):
    fillcolor(color_name)
    my_goto(*points[0])
    begin_fill()
    for p in points[1:]:
        goto(p)
    goto(points[0])
    end_fill()


# Filled circle from its center
def disc(x, y, r, color_name):
    my_goto(x, y - r)
    seth(0)
    fillcolor(color_name)
    begin_fill()
    circle(r)
    end_fill()


def backpack():
    shape_fill("#c8702e", [(-105, 40), (105, 40), (115, -75), (-115, -75)])
    disc(0, 55, 30, "#6b8f3a")


def legs():
    for s in (-1, 1):
        shape_fill("#8a7a55", [(s*8, -80), (s*52, -80), (s*56, -165), (s*16, -165)])
        shape_fill("#4a3426", [(s*14, -160), (s*60, -160), (s*78, -195), (s*14, -195)])


def body():
    shape_fill("#f2c94c", [(-60, 40), (60, 40), (52, -90), (-52, -90)])
    for s in (-1, 1):
        shape_fill("#c8702e", [(s*32, 40), (s*48, 40), (s*40, -55), (s*26, -55)])
    for y in (5, -25, -55):
        disc(0, y, 5, "#4a3426")


def arms():
    for s in (-1, 1):
        shape_fill("#f2c94c", [(s*55, 35), (s*80, 25), (s*125, -35), (s*102, -52)])
        disc(s*118, -52, 19, "#d99a6c")


def lantern():
    my_goto(118, -55)
    goto(118, -80)
    disc(118, -115, 45, "#fff3b0")
    shape_fill("#2f6f73", [(95, -80), (141, -80), (132, -93), (104, -93)])
    shape_fill("#ffd23f", [(100, -93), (136, -93), (136, -137), (100, -137)])
    shape_fill("#2f6f73", [(94, -137), (142, -137), (142, -150), (94, -150)])


def head():
    disc(0, 115, 78, "#d99a6c")
    for x in (-28, 28):
        disc(x, 118, 13, "#2b1b12")
        disc(x + 4, 123, 4, "#ffffff")
    my_goto(-22, 82)
    seth(-50)
    circle(29, 100)
    # bucket hat
    shape_fill("#6b8f3a", [(-70, 160), (70, 160), (48, 225), (-48, 225)])
    shape_fill("#4f6e2a", [(-105, 145), (105, 145), (72, 170), (-72, 170)])


if __name__ == '__main__':
    setup(800, 700)
    bgcolor("#f0f0f0")
    pensize(3)
    speed(9)

    backpack()
    legs()
    body()
    arms()
    lantern()
    head()

    my_goto(0, -260)
    write("Lantern Explorer", align="center", font=("Arial", 26, "bold"))
    hideturtle()
    mainloop()
