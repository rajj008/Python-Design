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


def cape():
    shape_fill("#f28c28", [(-60, 40), (60, 40), (120, -170), (-120, -170)])


def legs():
    for s in (-1, 1):
        shape_fill("#4b2e83", [(s*10, -80), (s*55, -80), (s*65, -180), (s*20, -180)])
        shape_fill("#f2c12e", [(s*18, -175), (s*68, -175), (s*85, -210), (s*18, -210)])


def body():
    shape_fill("#2e9e6a", [(-55, 45), (55, 45), (45, -90), (-45, -90)])
    shape_fill("#f2c12e", [(-48, -55), (48, -55), (46, -75), (-46, -75)])
    shape_fill("#ffffff", [(0, 25), (18, 0), (0, -30), (-18, 0)])


def arms():
    for s in (-1, 1):
        shape_fill("#2e9e6a", [(s*50, 40), (s*75, 30), (s*100, -45), (s*72, -55)])
        disc(s*90, -65, 20, "#f2c12e")


def head():
    disc(0, 120, 85, "#f6c7a5")
    # spiky hair
    shape_fill("#5a3420", [(-84, 135), (-95, 200), (-50, 190), (-30, 235),
                           (5, 200), (45, 232), (55, 188), (98, 195),
                           (84, 135), (40, 170), (-40, 170)])
    # goggles
    shape_fill("#4b2e83", [(-84, 140), (84, 140), (84, 122), (-84, 122)])
    for x in (-32, 32):
        disc(x, 128, 27, "#8fe3f0")
        disc(x, 126, 11, "#000000")
        disc(x + 4, 131, 4, "#ffffff")
    # smile
    my_goto(-22, 78)
    seth(-50)
    circle(29, 100)


def leaf_shield():
    disc(115, -55, 55, "#8a5a2b")
    disc(115, -55, 43, "#d9a866")
    fillcolor("#2e9e6a")
    my_goto(115, -90)
    seth(45)
    begin_fill()
    circle(50, 90)
    left(90)
    circle(50, 90)
    end_fill()
    my_goto(115, -90)
    goto(115, -35)


if __name__ == '__main__':
    setup(800, 700)
    bgcolor("#f0f0f0")
    pensize(3)
    speed(9)

    cape()
    legs()
    body()
    arms()
    head()
    leaf_shield()

    my_goto(0, -270)
    write("Leaf Guardian", align="center", font=("Arial", 26, "bold"))
    hideturtle()
    mainloop()
