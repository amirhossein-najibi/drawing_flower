import turtle
import numpy as np


# -------------------- تنظیمات صفحه --------------------
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 700
PETAL_COUNT = 12
PETAL_LENGTH = 145
PETAL_WIDTH = 48


def to_screen(points, angle_deg, center=(0, 0)):
    """چرخش نقاط با ماتریس دوران و انتقال آن‌ها به مرکز گل."""
    angle = np.radians(angle_deg)
    rotation = np.array([
        [np.cos(angle), -np.sin(angle)],
        [np.sin(angle),  np.cos(angle)]
    ])
    return points @ rotation.T + np.array(center)


def draw_polygon(pen, points, fill_color, outline_color=None):
    """رسم یک چندضلعی با استفاده از مختصات NumPy."""
    if outline_color is None:
        outline_color = fill_color

    pen.penup()
    pen.goto(points[0, 0], points[0, 1])
    pen.pendown()
    pen.color(outline_color, fill_color)
    pen.begin_fill()

    for x, y in points[1:]:
        pen.goto(float(x), float(y))

    pen.goto(points[0, 0], points[0, 1])
    pen.end_fill()
    pen.penup()


def make_petal_points(length, width):
    """ساخت شکل یک گلبرگ با منحنی پارامتری."""
    t = np.linspace(0, np.pi, 90)
    x = length * np.sin(t)
    y = width * np.sin(t) * np.cos(t)
    return np.column_stack((x, y))


def draw_flower(pen):
    colors = [
        "#ff4f81", "#ff6b9a", "#f83e75",
        "#ff82a8", "#ed3971", "#ff739d"
    ]

    base_points = make_petal_points(PETAL_LENGTH, PETAL_WIDTH)

    # هر گلبرگ با ماتریس دوران NumPy در زاویه‌ای متفاوت قرار می‌گیرد.
    for i in range(PETAL_COUNT):
        angle = i * (360 / PETAL_COUNT)
        points = to_screen(base_points, angle, center=(0, 35))
        draw_polygon(pen, points, colors[i % len(colors)])

    # مرکز گل
    pen.goto(0, 35)
    pen.dot(58, "#ffd447")
    pen.dot(35, "#f5a623")
    for angle in range(0, 360, 30):
        x = 14 * np.cos(np.radians(angle))
        y = 14 * np.sin(np.radians(angle)) + 35
        pen.goto(float(x), float(y))
        pen.dot(5, "#fff1a8")


def draw_leaf(pen, center, angle, color):
    t = np.linspace(0, 2 * np.pi, 100)
    # بیضی برگ در دستگاه مختصات محلی
    x = 58 * np.cos(t)
    y = 25 * np.sin(t)
    local_points = np.column_stack((x, y))
    points = to_screen(local_points, angle, center=center)
    draw_polygon(pen, points, color, "#26734d")

    # رگبرگ وسط برگ
    axis = np.array([[-58, 0], [58, 0]])
    vein = to_screen(axis, angle, center=center)
    pen.color("#d5f0c2")
    pen.pensize(2)
    pen.penup()
    pen.goto(float(vein[0, 0]), float(vein[0, 1]))
    pen.pendown()
    pen.goto(float(vein[1, 0]), float(vein[1, 1]))
    pen.penup()


def draw_stem(pen):
    pen.color("#287a4b")
    pen.pensize(12)
    pen.penup()
    pen.goto(0, 20)
    pen.pendown()
    pen.goto(0, -250)
    pen.penup()

    draw_leaf(pen, (-35, -125), 155, "#48a868")
    draw_leaf(pen, (35, -190), 25, "#3d995d")


def main():
    screen = turtle.Screen()
    screen.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
    screen.title("گل زیبا با Turtle و NumPy")
    screen.bgcolor("#101b2d")
    screen.tracer(0)

    pen = turtle.Turtle()
    pen.speed(0)
    pen.hideturtle()

    draw_stem(pen)
    draw_flower(pen)

    # چند نقطه نورانی تزئینی در اطراف گل
    decorations = [(-250, 180), (245, 160), (-220, -80), (230, -120),
                   (170, 260), (-160, 260)]
    for x, y in decorations:
        pen.goto(x, y)
        pen.dot(7, "#ffe7a3")

    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    main()
