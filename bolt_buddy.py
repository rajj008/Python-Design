from turtle import *


# Jump without drawing a line
def my_goto(x, y):
    penup()
    goto(x, y)
    pendown()


# Filled box from its bottom-left corner, with rounded corners
def box(x, y, w, h, r, color_name):
    my_goto(x + r, y)
    seth(0)
    fillcolor(color_name)
    begin_fill()
    for side in (w, h, w, h):
        fd(side - 2*r)
        circle(r, 90)
    end_fill()


# Filled circle from its center
def disc(x, y, r, color_name):
    my_goto(x, y - r)
    seth(0)
    fillcolor(color_name)
    begin_fill()
    circle(r)
    end_fill()


def antenna():
    my_goto(0, 210)
    goto(0, 255)
    disc(0, 268, 14, "#ff7ac6")


def head():
    box(-110, 60, 220, 150, 40, "#9adbd3")
    box(-85, 85, 170, 100, 30, "#1f2a44")
    for x in (-38, 38):
        disc(x, 142, 18, "#b6ff5c")
        disc(x + 5, 148, 5, "#ffffff")
    pencolor("#b6ff5c")
    my_goto(-22, 112)
    seth(-50)
    circle(29, 100)
    pencolor("black")


def body():
    box(-20, 35, 40, 30, 8, "#6c7a89")
    box(-75, -90, 150, 130, 35, "#9adbd3")
    box(-45, -55, 90, 60, 12, "#ffffff")
    for x, c in ((-22, "#ff7ac6"), (0, "#7a5cff"), (22, "#b6ff5c")):
        disc(x, -25, 8, c)


def arms():
    for x in (-115, 85):
        box(x, -75, 30, 100, 15, "#6c7a89")
        disc(x + 15, -85, 24, "#7a5cff")


def wheel():
    box(-25, -130, 50, 45, 8, "#6c7a89")
    disc(0, -165, 50, "#1f2a44")
    disc(0, -165, 22, "#ff7ac6")


if __name__ == '__main__':
    setup(800, 700)
    bgcolor("#f0f0f0")
    pensize(3)
    speed(9)

    antenna()
    arms()
    wheel()
    body()
    head()

    my_goto(0, -270)
    write("Bolt Buddy", align="center", font=("Arial", 26, "bold"))
    hideturtle()
    mainloop()
