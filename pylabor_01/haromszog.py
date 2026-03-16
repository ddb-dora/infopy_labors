# Imagine Logo-zás pythonban - háromszög
import turtle

# jobbra néz, mozgassuk lentebb
turtle.up()
turtle.backward(90)
turtle.right(90)
turtle.forward(40)

# first side
turtle.left(105)
turtle.down()
turtle.width(3)
turtle.color("black")
turtle.left(45)
turtle.forward(120)

# second side
turtle.right(120)
turtle.forward(120)

# third side
turtle.right(120)
turtle.forward(120)

# ablak bezárása
turtle.done()
