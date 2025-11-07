from turtle import *
import colorsys

title("Cosmic Spiral - Pure Art")
speed(0)
bgcolor("black")
pensize(2)
hideturtle()

hue = 0.0
steps = 300

penup()
goto(100,150)
pendown()

for i in range(steps, 0, -1):
    # Rainbow colors
    rgb = colorsys.hsv_to_rgb(hue, 1, 1)
    pencolor(rgb)
    hue += 0.007
    
    left(i)
    forward(i * 0.8)

done()