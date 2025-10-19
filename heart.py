import math
from turtle import *

# --- Heart shape functions ---
def hearta(k):
    return 15 * math.sin(k) ** 3

def heartb(k):
    return 12 * math.cos(k) - 5 * math.cos(2*k) - 2 * math.cos(3*k) - math.cos(4*k)

# --- Turtle setup ---
speed(0)
bgcolor("black")
pensize(1)
hideturtle()

# --- Draw glowing heart effect ---
for i in range(10000):
    goto(hearta(i) * 20, heartb(i) * 20)
    for j in range(1):
        color("#022BB1")  # glow color
        goto(0, 0)

done()
