# draw frieze
from turtle import *

#draw basic element
for sides in range(1, 5):
    left(45)
    forward(50)
    left(45)

#move to new start position
    penup()
    left(90)
    forward(100)
    right(90)
    pendown()

