import pygame as game
game.init()

width_screen= 500
length_screen= 500
screen = game.display.set_mode((width_screen,length_screen))
game.display.set_caption("Ping Pong Game")
clock = game.time.Clock()
font = game.font.SysFont(None, 32)
# variables
speed_paddle = 1
speed_ball = 1
pos_y_paddle = 250
pos_x_ball = 250
player_paddle_speed = 5
pos_y_player_paddle = 0
score = 0


def paddle_auto(pos_y_paddle, speed_paddle):
    pos_y_paddle += speed_paddle
    if(pos_y_paddle > 487.5 or pos_y_paddle < 12.5):
        speed_paddle = -speed_paddle
    return pos_y_paddle, speed_paddle

def ball_auto(pos_x_ball, speed_ball):
    pos_x_ball += speed_ball
    if(pos_x_ball > 457.5 or pos_x_ball < 42.5):
        speed_ball = -speed_ball
    return pos_x_ball, speed_ball

def paddle_player(pos_y_player_paddle, player_paddle_speed):
    keys = game.key.get_pressed()
    if keys[game.K_UP]:
        pos_y_player_paddle -= player_paddle_speed
    if keys[game.K_DOWN]:
        pos_y_player_paddle += player_paddle_speed
    if pos_y_player_paddle < 0:
        pos_y_player_paddle = 0
    elif pos_y_player_paddle > 400:
        pos_y_player_paddle = 400
    return pos_y_player_paddle, player_paddle_speed

def IsTheGameOver(pos_y_paddle, pos_x_ball, pos_y_player_paddle, score):
    running = True
    if(int(pos_x_ball) == 457):
        if((pos_y_paddle >= pos_y_player_paddle and pos_y_paddle <= 100 + pos_y_player_paddle)):
            running = True
            score +=1
        else:
            running = False
        
    return running, score

def speed_addition(speed_paddle, speed_ball, score):
    if(speed_ball< (speed_ball+score//5)):
        speed_ball = speed_ball+score//5
    if(speed_paddle< (speed_paddle+score//2)):
        speed_paddle = speed_paddle+score//2
    return speed_paddle, speed_ball


running = True
while running:
    screen.fill((255, 200, 200))
    speed_paddle, speed_ball = speed_addition(speed_paddle, speed_ball, score)
    running, score = IsTheGameOver(pos_y_paddle, pos_x_ball, pos_y_player_paddle, score)
    pos_y_paddle, speed_paddle = paddle_auto(pos_y_paddle, speed_paddle)
    pos_x_ball, speed_ball = ball_auto(pos_x_ball, speed_ball)
    pos_y_player_paddle, player_paddle_speed = paddle_player(pos_y_player_paddle, player_paddle_speed)
    game.draw.line(screen,(255,0,0),(250,0),(250,500),5)
    game.draw.rect(screen,(0,130,0),(10,pos_y_paddle,20,100))
    game.draw.rect(screen,(0,130,0),(470,pos_y_player_paddle,20,100))
    game.draw.circle(screen,(0,130,0),(pos_x_ball,pos_y_paddle),12.5)
    scorecard = font.render(str(score/2), True, (0, 0, 0))
    screen.blit(scorecard, (10, 200))
    game.display.flip()
    clock.tick(60)
    for event in game.event.get():
        if event.type == game.QUIT:
            running = False


game.quit()
