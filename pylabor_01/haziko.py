import turtle

# Kezdetben jobbra néz és középen van, pozicionáljuk arrébb
turtle.up()
turtle.backward(50)
turtle.right(90)
turtle.forward(40)
turtle.left(150)
turtle.down()

turtle.width(3)

# tető
turtle.color("red")
turtle.forward(50)
turtle.right(120)
turtle.forward(50)
turtle.right(120)
turtle.forward(50)

# test
turtle.color("black")
turtle.left(90)
turtle.forward(60)
turtle.left(90)
turtle.forward(50)
turtle.left(90)
turtle.forward(60)

turtle.done()
