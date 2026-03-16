# teknőcgrafikát fogunk használni, a program elején kell
import turtle
 
# jobbra néz. piros kör
turtle.width(30)
turtle.color("red")
turtle.circle(100)
 
# ceruza fel, mozgás, ceruza le. fölfelé nézve marad
turtle.up()
turtle.forward(140)
turtle.left(90)
turtle.forward(70)
turtle.down()
 
# kitöltött, kék színű téglalap
turtle.width(1)
turtle.color("blue")
turtle.begin_fill()
turtle.forward(60)
turtle.left(90)
turtle.forward(280)
turtle.left(90)
turtle.forward(60)
turtle.left(90)
turtle.forward(280)
turtle.end_fill()
 
# ablak bezárására várunk, a program végén kell
turtle.done()
