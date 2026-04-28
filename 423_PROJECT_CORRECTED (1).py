from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random


bird_x = 75
bird_y = 300
game_paused = False
game_over = False
pipeli = []


pipe_x = 600
pipe_width = 50
bird_velocity = 0
gravity = 0.5
speed = 10
score = 0
frame_counter = 0




def findzone(x1, y1, x2, y2):
   dx = x2 - x1
   dy = y2 - y1
   if abs(dx) > abs(dy):
       if (dx >= 0 and dy >= 0):
           zone = 0
       elif (dx <= 0 and dy >= 0):
           zone = 3
       elif (dx <= 0 and dy <= 0):
           zone = 4
       elif (dx >= 0 and dy <= 0):
           zone = 7
   else:
       if (dx >= 0 and dy >= 0):
           zone = 1
       elif (dx <= 0 and dy >= 0):
           zone = 2
       elif (dx <= 0 and dy <= 0):
           zone = 5
       elif (dx >= 0 and dy <= 0):
           zone = 6
   return zone




def zone0(zone, x, y):
   if zone == 0:
       x1 = x
       y1 = y
   elif zone == 1:
       x1 = y
       y1 = x
   elif zone == 2:
       x1 = y
       y1 = -x
   elif zone == 3:
       x1 = -x
       y1 = y
   elif zone == 4:
       x1 = -x
       y1 = -y
   elif zone == 5:
       x1 = -y
       y1 = -x
   elif zone == 6:
       x1 = -y
       y1 = x
   elif zone == 7:
       x1 = x
       y1 = -y
   return (x1, y1)




def originalzone(zone, x, y):
   if zone == 0:
       x1 = x
       y1 = y
   elif zone == 1:
       x1 = y
       y1 = x
   elif zone == 2:
       x1 = -y
       y1 = x
   elif zone == 3:
       x1 = -x
       y1 = y
   elif zone == 4:
       x1 = -x
       y1 = -y
   elif zone == 5:
       x1 = -y
       y1 = -x
   elif zone == 6:
       x1 = y
       y1 = -x
   elif zone == 7:
       x1 = x
       y1 = -y
   return (x1, y1)



def drawcircle1(radius, center):
    x = 0
    y = radius
    d = 1 - radius 
    draw8way(x, y, center)

    while x <= y:
        if d < 0:
            d += 2 * x + 3
        else:
            d += 2 * (x - y) + 5
            y -= 1
        x += 1
        draw8way(x, y, center)


def draw8way(x, y, center):
    c0 = center[0]
    c1 = center[1]
    glBegin(GL_POINTS)
    glVertex2f(x + c0, y + c1)
    glVertex2f(y + c0, x + c1)
    glVertex2f(x + c0, -y + c1)
    glVertex2f(y + c0, -x + c1)
    glVertex2f(-y + c0, x + c1)
    glVertex2f(-x + c0, y + c1)
    glVertex2f(-y + c0, -x + c1)
    glVertex2f(-x + c0, -y + c1)
    glEnd()






def draw_line(x1, y1, x2, y2):
    zone = findzone(x1, y1, x2, y2)  # Determine the zone
    x1, y1 = zone0(zone, x1, y1)  # Transform to zone 0
    x2, y2 = zone0(zone, x2, y2)
    dx = x2 - x1
    dy = y2 - y1

    d = 2 * dy - dx  
    incrE = 2 * dy  
    incrNE = 2 * (dy - dx)  
    x = x1
    y = y1
    glPointSize(3)
    glBegin(GL_POINTS)

    while x <= x2:
        # Transform to original zone
        xo, yo = originalzone(zone, x, y)
        glVertex2f(xo, yo)

        if d <= 0:
            d += incrE  
        else:
            d += incrNE  
            y += 1
        x += 1
    glEnd()






def draw_bird():
   global bird_x, bird_y
   glColor3f(1.0, 0.0, 0.0)
   drawcircle1(25, (bird_x, bird_y))
   drawcircle1(4, (bird_x - 4, bird_y + 6))
   drawcircle1(4, (bird_x + 4, bird_y + 6))
   glPointSize(4.0)
   glColor3f(0, 0, 0.1)
   draw_line(bird_x - 5, bird_y + 13, bird_x, bird_y + 8)
   draw_line(bird_x, bird_y + 8, bird_x + 5, bird_y + 13)
   glColor3f(1.0, 0.4, 0.0)
   draw_line(bird_x, bird_y - 10, bird_x + 7, bird_y - 3)
   draw_line(bird_x + 7, bird_y - 3, bird_x + 14, bird_y - 10)
   draw_line(bird_x + 14, bird_y - 10, bird_x, bird_y - 10)
   draw_line(bird_x, bird_y - 10, bird_x + 6, bird_y - 17)
   draw_line(bird_x + 6, bird_y - 17, bird_x + 12, bird_y - 10)




def draw_rectangle(x1, y1, x2, y2):
   glBegin(GL_POINTS)
   for x in range(x1, x2):
       for y in range(y1, y2):
           glVertex2f(x, y)
   glEnd()




def draw_pipe(x, height, color):
   glColor3f(color[0], color[1], color[2])
   draw_rectangle(x, 600 - height, x + pipe_width, 600)  # top pipe
   draw_rectangle(x, 0, x + pipe_width, height)  # bottom pipe




def drawshapes():
   # Arrow
   glColor3f(0.5, 1.0, 1.0)
   draw_line(5, 650, 95, 650)
   draw_line(5, 650, 40, 680)
   draw_line(5, 650, 40, 620)


   # Pause/play button
   if game_paused:
       glColor3f(1.0, 1.0, 0.0)
       draw_line(220, 620, 220, 680)
       draw_line(220, 680, 280, 650)
       draw_line(280, 650, 220, 620)
   else:
       glColor3f(1.0, 1.0, 0.0)
       draw_line(220, 620, 220, 680)
       draw_line(280, 620, 280, 680)


  #cross
   glColor3f(1.0, 0.0, 0.0)
   draw_line(520, 620, 580, 680)
   draw_line(520, 680, 580, 620)


elapsed_time = 0




def update_elapsed_time(val):
   global elapsed_time
   elapsed_time += 1
   glutTimerFunc(1000, update_elapsed_time, 0) 


def display():
   global bird_x, bird_y, elapsed_time
   glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
   glLoadIdentity()
   for food in food_list:
       food_x, food_y, food_color = food
       if food_x < 25 :
           generate_food()


  
   if elapsed_time % 24 < 12:
       glColor3f(0.5, 0.8, 0.9) 


   else:  # Nighttime
       glColor3f(0.0, 0.0, 0.2)


   glPointSize(5.0) 
   glBegin(GL_POINTS)
   for i in range(0, 601, 5): 
       for j in range(0, 701, 5): 
           glVertex2f(i, j)
   glEnd()
   init()
   drawshapes()


   if not game_over:
       draw_bird()
       draw_food()
       for pipe_x, pipe_height, pipe_color in pipeli:
           draw_pipe(pipe_x, pipe_height, pipe_color)
   elif game_over:


       glColor3f(1.0, 1.0, 1.0)
       glRasterPos2f(250, 350)


       for ch in "Game Over!":
           glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ctypes.c_int(ord(ch)))
       glRasterPos2f(200, 300)
       for ch in "Your score is: " + str(score):
           glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ctypes.c_int(ord(ch)))
       glRasterPos2f(150, 250)
   glutSwapBuffers()




def check_collision():
   global bird_x, bird_y, pipeli, pipe_width


   bird_left = bird_x - 25
   bird_right = bird_x + 25
   bird_top = bird_y + 25
   bird_bottom = bird_y - 25


   for pipe_x, pipe_height, _ in pipeli:
       pipe_top = pipe_height
       pipe_bottom = 600 - pipe_height
       pipe_left = pipe_x
       pipe_right = pipe_x + pipe_width


       if (bird_left < pipe_right and bird_right > pipe_left):
           if (bird_top > pipe_bottom or bird_bottom < pipe_top):
               # print("Collision detected!")
               return True


   return False




def update(dt):
   global bird_y, bird_velocity, pipeli, game_paused, game_over, bird_x, pipe_x, pipe_width, score
   if not game_over:
       check_food_collision()


   if not game_paused:
       bird_y -= bird_velocity
       bird_velocity -= gravity
       for i in range(len(food_list)):
           food = food_list[i]
           food_x, food_y, food_color = food


           food_x -= 2
           food_list[i] = (food_x, food_y, food_color)


   if bird_y > 630:
       bird_y = 620
   elif bird_y < 0:
       bird_y = 0


   if len(pipeli) == 0 or pipeli[-1][0] < 600 - 150:
       pipe_height = random.randint(80, 200)
       pipe_color = (random.uniform(0, 1), random.uniform(0, 1), random.uniform(0, 1))
       pipeli.append((pipe_x, pipe_height, pipe_color))


   pipeli = [(x - 10, height, color) for x, height, color in pipeli if x > 0]
   if check_collision():
       game_over = True


   if not game_over:
       for pipe in pipeli:
           if bird_x > pipe[0] + pipe_width:
               score += 1
               print("Score increased! New score:", score)
               pipeli.remove(pipe)


   if not game_paused:
       glutTimerFunc(100, update, 0)
   glutPostRedisplay()




def restart_game():
   global bird_x, bird_y, game_paused, game_over, pipeli, pipe_x, pipe_width, bird_velocity, gravity, speed, score, life_count
   bird_x = 75
   bird_y = 300
   game_paused = False
   game_over = False
   pipeli = []
   score = 0
   pipe_x = 600
   pipe_width = 80
   bird_velocity = 0
   gravity = 0.5
   speed = 10
   life_count = 0
   glutPostRedisplay()




life_count = 3
food_list = []




def generate_food():
   global pipeli, food_list
   food_list = []


   for _ in range(1):
       while True:
           x = random.randint(400, 500)
           y = random.randint(300, 400)
           if all(pipe_x + pipe_width / 2 < x or pipe_x - pipe_width / 2 > x or
                  700 - pipe_height < y < 700 - pipe_height + 200 for pipe_x, pipe_height, _ in pipeli):
               break


       color = random.choice(['red', 'blue'])
       food_list.append((x, y, color))




def check_food_collision():
   global bird_x, bird_y, food_list, score, life_count, game_over, pipeli


   bird_left = bird_x - 25
   bird_right = bird_x + 25
   bird_top = bird_y + 25
   bird_bottom = bird_y - 25


   for food in food_list:
       food_x, food_y, food_color = food
       if (bird_left < food_x + 10 and bird_right > food_x - 10 and
               bird_top > food_y - 10 and bird_bottom < food_y + 10):
           if food_color == 'red':
               life_count -= 1
               print("Hit a bomb! Life remaining:", life_count)
               if life_count == 0:
                   game_over = True
                   print("Game over! Total score:", score)




           else:
               score += 3
               print("Score increased! New score:", score)
           food_list.remove(food)
           generate_food()
           break


   food_to_remove = []
   for food in food_list:
       food_x, food_y, food_color = food
       for pipe_x, pipe_height, _ in pipeli:
           if (pipe_x - pipe_width / 2 < food_x < pipe_x + pipe_width / 2 and
                   (700 - pipe_height < food_y < 700 or 0 < food_y < pipe_height)):
               food_to_remove.append(food)
               break


   for food in food_to_remove:
       food_list.remove(food)
       generate_food()




pipe_x_list = []
pipe_height_list = []


pipe_height = random.randint(80, 200)
pipe_color = (random.uniform(0, 1), random.uniform(0, 1), random.uniform(0, 1))
pipeli.append((pipe_x, pipe_height, pipe_color))


generate_food()




def draw_food():
   global food_list
   glPointSize(15.0)
   glBegin(GL_POINTS)
   for food in food_list:
       food_x, food_y, food_color = food
       if food_color == 'red':
           glColor3f(0.5, 0.0, 0.0)
       else:
           glColor3f(0.0, 0.0, 1.0)
       glVertex2f(food_x, food_y)
   glEnd()




def mouseListener(button, state, x, y):
   global game_paused, game_over
   if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
       y = 700 - y
       if 5 <= x <= 95 and 605 <= y <= 695:
           print("Starting Over!")
           restart_game()
       elif 220 <= x <= 280 and 605 <= y <= 695:
           game_paused = not game_paused
           if not game_paused:
               glutTimerFunc(100, update, 0)
       elif 520 <= x <= 580 and 605 <= y <= 695:
           print("Goodbye!")
           glutLeaveMainLoop()




def keyboard(key, x, y):
   global bird_velocity, bird_x
   if key == b' ':
       bird_velocity = speed
   if key == b"m":
       bird_x = bird_x + 10
   if key == b"n":
       bird_x = bird_x - 10




def init():
   glViewport(0, 0, 600, 700)
   glMatrixMode(GL_PROJECTION)
   glLoadIdentity()
   glOrtho(0, 600, 0, 700, 0, 1)
   glMatrixMode(GL_MODELVIEW)
   glLoadIdentity()

import math

glutInit()
glutInitDisplayMode(GLUT_RGBA)
glutInitWindowSize(600, 700)
glutInitWindowPosition(0, 0)
wind = glutCreateWindow(b"Flappy Bird On A Rush")
glutDisplayFunc(display)
glutTimerFunc(100, update, 0)
glutTimerFunc(1000, update_elapsed_time, 0)


glutMouseFunc(mouseListener)
glutKeyboardFunc(keyboard)
glutMainLoop()
