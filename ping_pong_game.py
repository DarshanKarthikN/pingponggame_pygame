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
waiting_for_score = False
kill_time = 0
wait_time = 500


def paddle_auto(pos_y_paddle, speed_paddle):
    pos_y_paddle += speed_paddle
    if(pos_y_paddle > 487.5 or pos_y_paddle < 12.5):
        speed_paddle = -speed_paddle
    return pos_y_paddle, speed_paddle

def ball_auto(pos_x_ball, speed_ball):
    pos_x_ball += speed_ball
    if(pos_x_ball > 457.5):
        pos_x_ball = 457.5
        speed_ball = -speed_ball
    if (pos_x_ball < 42.5):
        pos_x_ball = 42.5 - speed_ball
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

def IsTheGameOver(pos_y_paddle, pos_x_ball, pos_y_player_paddle, kill_time):
    global waiting_for_score
    HasScoreChanged = False
    if(int(pos_x_ball) >= 457):
        if not(pos_y_player_paddle <= pos_y_paddle <= pos_y_player_paddle+100):
            IsGameRunning = False
            waiting_for_score = False
        else:
            IsGameRunning = True
            if not waiting_for_score:
                waiting_for_score = True
                kill_time = game.time.get_ticks()
                HasScoreChanged = True
    else:
        IsGameRunning = True
    return IsGameRunning, HasScoreChanged, kill_time

def speed_addition(speed_paddle, speed_ball, score, HasScoreChanged):
    global waiting_for_score, kill_time, wait_time
    if waiting_for_score and game.time.get_ticks() - kill_time >= wait_time:
        score += 1
        waiting_for_score = False
    carry = speed_ball/abs(speed_ball)
    if HasScoreChanged:
        speed_ball = carry*(min(abs(speed_ball) + 0.50, 15))
        speed_paddle = min(speed_paddle + 0.25, 5)
    return speed_paddle, speed_ball, score

displaymsg = False
running = True
while running:
    screen.fill((255, 200, 200))
    if not displaymsg:
        IsGameRunning, HasScoreChanged, kill_time = IsTheGameOver(pos_y_paddle, pos_x_ball, pos_y_player_paddle, kill_time)
        speed_paddle, speed_ball, score = speed_addition(speed_paddle, speed_ball, score, HasScoreChanged)
        pos_y_paddle, speed_paddle = paddle_auto(pos_y_paddle, speed_paddle)
        pos_x_ball, speed_ball = ball_auto(pos_x_ball, speed_ball)
        pos_y_player_paddle, player_paddle_speed = paddle_player(pos_y_player_paddle, player_paddle_speed)
    game.draw.line(screen,(255,0,0),(250,0),(250,500),5)
    game.draw.rect(screen,(0,130,0),(10,pos_y_paddle,20,100))
    game.draw.rect(screen,(0,130,0),(470,pos_y_player_paddle,20,100))
    game.draw.circle(screen,(0,130,0),(pos_x_ball,pos_y_paddle),12.5)
    scorecard = font.render(str(int(score)), True, (0, 0, 0))
    screen.blit(scorecard, (10, 200))
    if not IsGameRunning:
        speed_ball = 0
        speed_paddle = 0
        displaymsg = True
    if displaymsg: 
        game_over = font.render("GAME OVER press R", True, (0, 0, 0))
        screen.blit(game_over, (150, 245))

    game.display.flip()
    clock.tick(100)
    for event in game.event.get():
        if event.type == game.QUIT:
            running = False
        if (event.type == game.KEYDOWN and event.key == game.K_r):
            speed_paddle = 1
            speed_ball = 1
            pos_y_paddle = 250
            pos_x_ball = 250
            player_paddle_speed = 5
            pos_y_player_paddle = 0
            score = 0
            displaymsg = False
            waiting_for_score = False
            wait_time = 500

game.quit()
