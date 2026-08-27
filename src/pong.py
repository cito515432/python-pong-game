import turtle

wn= turtle.Screen() #Se crea una ventana
wn.title("Pong") #Titulo de la pagina
wn.bgcolor("black") #Cambiar color de la pantalla
wn.setup(width=800, height=600)#Tamaños de la ventana
wn.tracer(0) #animacion para que corra fluyamente

#Motor de juego--------------------------------------
#Jugador A
jugadorA= turtle.Turtle() #Movimiento con rastro
jugadorA.speed(0) #Velocidad del juego
jugadorA.shape("square")#Forma de la figura
jugadorA.color("light green")#Color de la figura
jugadorA.penup()#Quita la linea que deja la figura
jugadorA.goto(-350,0)#Coordenadas tipo plano carteciano (parte izq)
jugadorA.shapesize(stretch_wid=5, stretch_len=1)#Tamaño del cuadrado (20 x 20)

#jugadorB
jugadorB= turtle.Turtle() #Movimiento con rastro
jugadorB.speed(0) #Velocidad del juego
jugadorB.shape("square")#Forma de la figura
jugadorB.color("light green")#Color de la figura
jugadorB.penup()#Quita la linea que deja la figura
jugadorB.goto(350,0)#Coordenadas tipo plano carteciano (parte derecha)
jugadorB.shapesize(stretch_wid=5, stretch_len=1)#Tamaño del cuadrado (20 x 20)

#pelota
pelota= turtle.Turtle() #Movimiento con rastro
pelota.speed(0) #Velocidad del juego
pelota.shape("circle")#Forma de la figura
pelota.color("pink")#Color de la figura
pelota.penup()#Quita la linea que deja la figura
pelota.goto(0,0)#Coordenadas tipo plano carteciano (empieza en coordenada 0,0)
pelota.dx= 1 #Cambio en x (Movimiento cada 1 pixeles)
pelota.dy= 1 #Cambio en y (Movimiento cada 1 pixeles)

#Divicion para el juego
division=turtle.Turtle() #Movimiento con rastro (se necesita para la divicion)
division.color("white")
division.goto(0,400)
division.goto(0,-400)

#Marcador del juego
MarcadorA = 0
MarcadorB = 0

#Pen
pen = turtle.Turtle()
pen.speed(0)
pen.color("light blue")
pen.penup()
pen.hideturtle() #Para que se borre la imagen que crea
pen.goto(0,260)
pen.write("Jugador A: 0		Jugador B: 0", align = "center", font=("Courier", 24, "normal")) #Tipo grafia y marcador

#-----------------------------------------------------------------

#---------JUGADOR A-------------

#Funciones
def jugadorA_arriba():
    y = jugadorA.ycor() #Coordenada 
    y += 20 #Aumenta 20 para aumentar (hacia arriba)
    jugadorA.sety(y) #Recargar la coordenada
def jugadorA_abajo():
    y = jugadorA.ycor() #Coordenada 
    y -= 20 #Aumenta 20 para disminuir (hacia abajo)
    jugadorA.sety(y) #Recargar la coordenada

#---------JUGADOR B-------------
#Funciones
def jugadorB_arriba():
    y = jugadorB.ycor() #Coordenada 
    y += 20 #Aumenta 20 para aumentar (hacia arriba)
    jugadorB.sety(y) #Recargar la coordenada
def jugadorB_abajo():
    y = jugadorB.ycor() #Coordenada 
    y -= 20 #Aumenta 20 para disminuir (hacia abajo)
    jugadorB.sety(y) #Recargar la coordenada

#Movimiento A-B
wn.listen() #Que ocurre en la pantalla
wn.onkeypress(jugadorA_arriba, "w") #Para que el cuadrado suba (press= precionado el boton)
wn.onkeypress(jugadorA_abajo, "s") #Para bajar
wn.onkeypress(jugadorB_arriba, "Up") #El cuadro sube con el teclado
wn.onkeypress(jugadorB_abajo, "Down") #El cuadro baja con el telado
#---------PELOTA-------------
while True:
    wn.update()#Actualizar
    pelota.setx(pelota.xcor()+pelota.dx)#Aumenta la coordenada x cada 3 pixeles
    pelota.sety(pelota.ycor()+pelota.dy)#Aumenta la coordenada y cada 3 pixeles
    #Bordes de la ventana
    if pelota.ycor() >290: #Si la pelota llega a la parte superior
        pelota.dy *= -1 #Se revierte el movimiento
    if pelota.ycor() <-290: #Si llega a la parte inferior 
        pelota.dy *= -1 #se revierte el movimiento
    #Regresa al centro
    if pelota.xcor() >390: #Borde
        pelota.goto(0,0) #Redimencionarse en el origen
        pelota.dx *=-1 #Para que se vaya a otro lado
        MarcadorA += 1 #Puntaje
        pen.clear() #Actualizar el puntaje
        pen.write("Jugador A: {}		Jugador B: {}".format(MarcadorA,MarcadorB), align = "center", font=("Courier", 24, "normal"))
    if pelota.xcor() <-390:
        pelota.goto(0,0) #Redimencionarse en el origen
        pelota.dy *=-1 #Para que se vaya a otro lado
        MarcadorB += 1 #Puntaje
        pen.clear() #Actualizar el puntaje
        pen.write("Jugador A: {}		Jugador B: {}".format(MarcadorA,MarcadorB), align = "center", font=("Courier", 24, "normal"))
    if ((pelota.xcor() > 340 and pelota.xcor() < 350) 
			and (pelota.ycor() < jugadorB.ycor() + 100
			and pelota.ycor() > jugadorB.ycor() - 150)): #Movimiento entre el rango del jugador y la pelota
            pelota.dx *= -1 #Invertir
            pelota.dy *= 1

    if ((pelota.xcor() < -340 and pelota.xcor() > -350)
			and (pelota.ycor() < jugadorA.ycor() + 150
			and pelota.ycor() > jugadorA.ycor() - 150)): #Movimiento entre el rango del jugador y la pelota
            pelota.dx *= -1 #Invertir
            pelota.dy *= 1