import turtle

# szín, tollvastagság
turtle.color("black")
turtle.width(3)

# fej
turtle.circle(50)

# neck
turtle.right(90)
turtle.forward(20)

# arms
turtle.right(90)
turtle.forward(50)
turtle.right(180)
turtle.forward(100)
turtle.up()
turtle.backward(50)

# body
turtle.right(90)
turtle.down()
turtle.forward(50)

# legs
turtle.right(45)
turtle.forward(70)
turtle.up()
turtle.backward(70)
turtle.down()
turtle.left(90)
turtle.forward(70)

# end
turtle.done()
