import pygame as g
g.init()

running = True
white = (255,255,255)
black = (0,0,0)
window_size = 850
box_size = 20
screen = g.display.set_mode((window_size,window_size))
x = (window_size/2)
y = (window_size/2)
square = (x,y, box_size, box_size)
directionx= 0.5
directiony=0


def render(snake):
    g.draw.rect(screen, white, snake) 

def handle_events(event):
    global running
    if event.type == g.QUIT:
        running = False
    if event.type == g.KEYDOWN:
        return event.key

def direction(key):
    global directionx
    global directiony
    if key == g.K_LEFT and directionx!=0.5:
        directionx= -0.5
        directiony=0
    if key == g.K_RIGHT and directionx!=-0.5:
        directionx= 0.5
        directiony=0
    if key == g.K_DOWN and directiony!=-0.5:
        directiony= 0.5
        directionx=0
    if key == g.K_UP and directiony!=0.5:
        directiony=-0.5
        directionx=0
    dir=[directionx,directiony]
    return dir
        

def game_loop():
    global running
    global square
    while running:
        square = list(square)
        square[0] = square[0]%window_size
        square[1] = square[1]%window_size
        render(square)
        g.display.flip()
        for event in g.event.get():
            k=handle_events(event)
        dir = direction(k)
        square[0]+= dir[0]
        square[1]+= dir[1]
        screen.fill(black)

game_loop()