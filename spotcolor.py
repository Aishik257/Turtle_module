#import colorgram
#
#rgb_colors = []
#colors = colorgram.extract('image.png',25)
#for color in colors:
#    r = color.rgb.r
#    g = color.rgb.g
#    b = color.rgb.b
#    new_color = (r,g,b)
#    rgb_colors.append(new_color)
#
#print(rgb_colors)

import turtle as turtle_module
import random
turtle_module.colormode(255)
tim = turtle_module.Turtle()
tim.hideturtle()
tim.penup()
color = [(246, 246, 245), (148, 73, 56), (242, 224, 230), (231, 208, 78), (39, 94, 157), (188, 129, 168), (158, 50, 93), (244, 160, 78), (206, 229, 228), (51, 127, 90), (30, 85, 80), (240, 93, 38), (58, 41, 81), (197, 81, 102), (81, 192, 106), (72, 162, 194), (239, 244, 246), (65, 151, 181), (80, 174, 111), (163, 200, 202)]
tim.setheading(225)
tim.forward(300)
tim.setheading(0)
number_of_dots = 100
tim.speed("fastest")


for count in range(1, number_of_dots + 1):
    tim.dot(20,random.choice(color))
    tim.forward(50)
    if count % 10 == 0:
        tim.setheading(90)
        tim.forward(50)
        tim.setheading(180)
        tim.forward(500)
        tim.setheading(0)

screen = turtle_module.Screen()
screen.exitonclick()