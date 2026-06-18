import pygame, random, math, sys
from pygame.locals import *
from pygame import mixer

pygame.init()

clock = pygame.time.Clock()
fps = 60

screen_width = 864
screen_height = 800

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('FLYING DRAGON')

#define font
font = "Bauhaus 93"
font_2 = pygame.font.SysFont('Bauhaus 93', 60)

#define colours
light_grey = (200,200,200)
light_blue = (0,255,255)
red=(200, 0, 0)
green=(0, 200, 0)
white=(255, 255, 255)
black=(0, 0, 0)

#define game variables
ground_scroll = 0
bg_scroll = 0
scroll_speed = 4
scroll_vel = 5
flying = False
game_over = False

pipe_gap = 300
saw_gap = 300
fire_gap = 400
pipe_frequency = 1500 #milliseconds
saw_frequency = 1500 #milliseconds
fire_frequency = 1500 #milliseconds
flag_frequency = 1500 #milliseconds
last_pipe = pygame.time.get_ticks() - pipe_frequency
last_saw = pygame.time.get_ticks() - saw_frequency
last_fire = pygame.time.get_ticks() - fire_frequency
last_flag = pygame.time.get_ticks() - fire_frequency
pass_pipe = False
pass_saw = False
pass_fire = False
pass_flag= False

score = 0
finish_player = 0
time_interval = 1000 
time_event = pygame.USEREVENT + 1
pygame.time.set_timer(time_event, time_interval)
pause = False

#background music and sound effects
mixer.music.load('bg_background.wav')
mixer.music.set_volume(0.5)

#load images
bg = pygame.image.load('bg.png')
bg2 = pygame.image.load('bg2.png')
bg3 = pygame.image.load('bg3.png')

bg_width = bg.get_width()
bg_rect = bg.get_rect()

bg_width2 = bg2.get_width()
bg_rect2 = bg2.get_rect()

bg_width3 = bg3.get_width()
bg_rect3 = bg3.get_rect()

ground_img = pygame.image.load('ground.png')
ground_img2 = pygame.image.load('ground2.jpg')
ground_img3 = pygame.image.load('ground3.jpg')

restart_img = pygame.image.load('restart.png')
start_img = pygame.image.load('start.png')
quit_img = pygame.image.load('quit.png')
next_img = pygame.image.load('next_lvl.png')
return_img = pygame.image.load('return.png')
back_img = pygame.image.load('back.png')
leaderboard_img = pygame.image.load('leaderboard.png')
buy_img = pygame.image.load('buy.png')
dont_buy_img = pygame.image.load('dont_buy.png')

level1_img = pygame.image.load('level_1.png')
level2_img = pygame.image.load('level_2.png')
level3_img = pygame.image.load('level_3.png')

#function for outputting text onto the screen
def draw_text(text, font_2, text_col, x, y):
	img = font_2.render(text, True, text_col)
	screen.blit(img, (x, y))

def text_format(message, textFont, textSize, textColor):
    newFont=pygame.font.SysFont(textFont, textSize)
    newText=newFont.render(message, 0, textColor)
    return newText

def reset_game():
	pipe_group.empty()
	saw_group.empty()
	fire_group.empty()
	flag_group.empty()
	flappy.rect.x = 100
	flappy.rect.y = int(screen_height / 2)
	score = 0
	return score

def unpause():
    global pause
    pause = False
    
def title_animation():
        menu = True
        
        mixer.music.play(-1)
        
        #create button instance
        button_start = Button(screen_width // 2 - 100, screen_height // 2 - 50, start_img)
        button_ldbr = Button(screen_width // 2 - 100, screen_height // 2 + 50, leaderboard_img)
        button_quit = Button(screen_width // 2 - 100, screen_height // 2 + 150, quit_img)
        
        while menu:
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                        pygame.quit()
                        sys.exit()

            screen.fill((0, 0, 0))  # Fill the screen with black
            screen.blit(bg, (0, 0))
            title=text_format("FLYING DRAGON", font, 90, white)

            # Menu UI
            title_rect=title.get_rect()
            
            if button_start.draw():
                menu = False
                select_level()
            elif button_ldbr.draw():
                leaderboard()
            elif button_quit.draw():
                pygame.quit()
                sys.exit()

            # Menu Text
            screen.blit(title, (screen_width/2 - (title_rect[2]/2), 120))
            pygame.display.update()
            clock.tick(60)

def leaderboard():
        menu = True
        
        #create button instance
        button_buy = Button(screen_width // 2 - 300, screen_height // 2 + 300, buy_img)
        button_dont_buy = Button(screen_width // 2 + 100, screen_height // 2 + 300, dont_buy_img)
        
        while menu:
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                        pygame.quit()
                        sys.exit()

            screen.fill((0, 0, 0))  # Fill the screen with black
            screen.blit(bg, (0, 0))
            text = "To access the global leaderboards and view your ranking "
            text2 = "among other players, a monthly subscription of 100 pesos is "
            text3 =  "required. This subscription unlocks this feature and allows "
            text4 = "you to compete for the top spots."
            title=text_format(text, font, 30, white)
            title2=text_format(text2, font, 30, white)
            title3=text_format(text3, font, 30, white)
            title4=text_format(text4, font, 30, white)

            # Menu UI
            title_rect=title.get_rect()
            title_rect2=title2.get_rect()
            title_rect3=title3.get_rect()
            title_rect4=title4.get_rect()
            
            if button_buy.draw():
                menu = True
            if button_dont_buy.draw():
                menu = False
                title_animation()

            # Menu Text
            screen.blit(title, (screen_width/2 - (title_rect[2]/2), 200))
            screen.blit(title2, (screen_width/2 - (title_rect2[2]/2), 250))
            screen.blit(title3, (screen_width/2 - (title_rect3[2]/2), 300))
            screen.blit(title4, (screen_width/2 - (title_rect4[2]/2), 350))
            pygame.display.update()
            clock.tick(60)

def select_level():
    select = True
    
    button_lvl1 = Button(screen_width // 2 - 100, screen_height // 2 + 0, level1_img)
    button_lvl2 = Button(screen_width // 2 - 100, screen_height // 2 + 80, level2_img)
    button_lvl3 = Button(screen_width // 2 - 100, screen_height // 2 + 160, level3_img)
    button_back = Button(screen_width // 2 - 100, screen_height // 2 + 240, back_img)

    buttons = [button_lvl1, button_lvl2, button_lvl3, button_back]

    while select:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                for button in buttons:
                    if button.rect.collidepoint(event.pos):
                        if button == button_lvl1:
                            mixer.music.fadeout(1000)
                            stage_1()
                        elif button == button_lvl2:
                            mixer.music.fadeout(1000)
                            stage_2()
                        elif button == button_lvl3:
                            mixer.music.fadeout(1000)
                            stage_3()
                        elif button == button_back:
                            select = False
                            title_animation()

        screen.fill((0, 0, 0))
        screen.blit(bg, (0, 0))
        title = text_format("SELECT LEVEL", font, 90, white)
        title_rect = title.get_rect()
        screen.blit(title, (screen_width / 2 - (title_rect[2] / 2), 120))

        for button in buttons:
            button.draw()

        pygame.display.update()
        clock.tick(60)
            
def pause_menu():

    while pause:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_SPACE:
                        unpause()
                
        # Menu UI
        pause_bg = pygame.Surface([screen_width,screen_height], pygame.SRCALPHA, 32)
        pause_bg = pause_bg.convert_alpha()
        title=text_format("Paused", font, 140, white)
        text_cont = text_format("Press Space to Continue", font, 30, white)

 
        title_rect=title.get_rect()
        cont_rect=text_cont.get_rect()

        # Menu Text
        screen.blit(title, (screen_width/2 - (title_rect[2]/2), 200))
        screen.blit(text_cont, (screen_width/2 - (cont_rect[2]/2), 500))

        pygame.display.update()
        clock.tick(15)

def finish_menu():

    global finish_player, score
    
    button_next = Button(screen_width // 2 - 100, screen_height // 2, next_img)
    button_return = Button(screen_width // 2 - 100, screen_height // 2 + 100, return_img)
    
    while pause:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
                
        # Menu UI
        pause_bg = pygame.Surface([screen_width,screen_height], pygame.SRCALPHA, 32)
        pause_bg = pause_bg.convert_alpha()
        if finish_player == 3:
                title=text_format("Congratulations!", font, 90, white)
        else:
                title=text_format("Level Complete!", font, 90, white)
                

        if finish_player == 1:
            if button_next.draw():
                flying = False
                stage_2()
                    
        elif finish_player == 2:
            if button_next.draw():
                flying = False
                stage_3()
                    
        if button_return.draw():
                score = 0
                flying = False
                select_level()
                    
        title_rect=title.get_rect()

        # Menu Text
        screen.blit(title, (screen_width/2 - (title_rect[2]/2), 200))

        pygame.display.update()
        clock.tick(15)

class Bird(pygame.sprite.Sprite):

    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.images = []
        self.index = 0
        self.counter = 0
        for num in range (1, 4):
            img = pygame.image.load(f"bird{num}.png")
            self.images.append(img)
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [x + 120, y]
        self.vel = 0
        self.clicked = False

    def update(self):

        if flying == True:
            #apply gravity
            self.vel += 0.5
            if self.vel > 8:
                self.vel = 8
            if self.rect.bottom < 768:
                self.rect.y += int(self.vel)

        if game_over == False:
            #jump
            flap = mixer.Sound('dragon.wav')
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:   
                if flying == True:
                    flap.play()
                self.clicked = True
                self.vel = -10
            if pygame.mouse.get_pressed()[0] == 0:
                self.clicked = False
                flap.stop()

            #handle the animation
            flap_cooldown = 5
            self.counter += 1
            
            if self.counter > flap_cooldown:
                self.counter = 0
                self.index += 1
                if self.index >= len(self.images):
                    self.index = 0
                self.image = self.images[self.index]


            #rotate the bird
            self.image = pygame.transform.rotate(self.images[self.index], self.vel * -2)
        else:
            #point the bird at the ground
            self.image = pygame.transform.rotate(self.images[self.index], -90)



class Pipe(pygame.sprite.Sprite):

    def __init__(self, x, y, position):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("pipe.png")
        self.rect = self.image.get_rect()
        #position variable determines if the pipe is coming from the bottom or top
        #position 1 is from the top, -1 is from the bottom
        if position == 1:
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect.bottomleft = [x , y - int(pipe_gap / 2)]
        elif position == -1:
            self.rect.topleft = [x, y + int(pipe_gap / 2)]


    def update(self):
        self.rect.x -= scroll_speed
        if self.rect.right < 0:
            self.kill()

class Saw(pygame.sprite.Sprite):

    def __init__(self, x, y, position):

        global scroll_vel
        
        pygame.sprite.Sprite.__init__(self)
        self.images = []
        self.current_sprite = 0
        for num in range (1, 4):
                self.images.append(pygame.image.load(f"saw{num}.png"))
        self.image = self.images[self.current_sprite]
        
        self.rect = self.image.get_rect()
        #position variable determines if the pipe is coming from the bottom or top
        #position 1 is from the top, -1 is from the bottom
        if position == -1:
            self.rect.bottomleft = [x , y - int(pipe_gap / 2)]
                    
        if position == 1:
            self.rect.topleft = [x, y + int(pipe_gap / 2)]



    def update(self):
            
        self.current_sprite+=1

        if(self.current_sprite >= len(self.images)):
            self.current_sprite = 0

        self.image = self.images[self.current_sprite]
                        
        self.rect.x -= scroll_speed
        if self.rect.right < 0:
            self.kill()

class Fire(pygame.sprite.Sprite):

    def __init__(self, x, y, position):

        global scroll_vel
        
        pygame.sprite.Sprite.__init__(self)
        self.images = []
        self.current_sprite = 0
        for num in range (1, 9):
                self.images.append(pygame.image.load(f"fire{num}.png"))
        self.image = self.images[self.current_sprite]
        
        self.rect = self.image.get_rect()
        #position variable determines if the pipe is coming from the bottom or top
        #position 1 is from the top, -1 is from the bottom
        rand_pos = []
        position = random.randrange(-1, 2, 2)
        if position == -1:
            self.rect.bottomleft = [x , y - int(fire_gap / 2)]
                    
        if position == 1:
            self.rect.topleft = [x, y + int(fire_gap / 2)]
            if self.rect.left >=800 or self.rect.left<100:
                    scroll_vel*= -1

    def update(self):

        self.rect.left += scroll_vel
                    
        self.current_sprite+=1

        if(self.current_sprite >= len(self.images)):
            self.current_sprite = 0

        self.image = self.images[self.current_sprite]
                        
        self.rect.x -= scroll_speed
        if self.rect.right < 0:
            self.kill()

class Button():
    def __init__(self, x, y, image):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

    def draw(self):
        action = False

        #get mouse position
        pos = pygame.mouse.get_pos()

        #check mouseover and clicked conditions
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1:
                action = True

        #draw button
        screen.blit(self.image, (self.rect.x, self.rect.y))

        return action

class Flag(pygame.sprite.Sprite):

    def __init__(self, x, y, position):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("finish_line.png")
        self.rect = self.image.get_rect()
        #position variable determines if the pipe is coming from the bottom or top
        #position 1 is from the top, -1 is from the bottom
        self.rect.bottomleft = [x, y - int(pipe_gap / 2)]


    def update(self):
        self.rect.x -= scroll_speed
        if self.rect.right < 0:
            self.kill()

pipe_group = pygame.sprite.Group()
saw_group = pygame.sprite.Group()
fire_group = pygame.sprite.Group()
flag_group = pygame.sprite.Group()
bird_group = pygame.sprite.Group()

flappy = Bird(100, int(screen_height / 2))

bird_group.add(flappy)

#create restart button instance
button_restart = Button(screen_width // 2 - 100, screen_height // 2 - 100, restart_img)
button_return = Button(screen_width // 2 - 100, screen_height // 2, return_img)

def stage_1():
        global bg_scroll, ground_scroll, score, flying, game_over, last_pipe, last_flag, finish_player, pause
        
        reset_game()
        game_over = False
        bg_scroll = 0
        finish_player = 0
        fly_bg = mixer.Sound('flying.wav')
        fly_bg.play()
        
        run = True
        while run:
            
            clock.tick(fps)
                
            #draw background
            if flying == False and game_over == False:
                    screen.blit(bg, (0,0))
            else:
                    tiles = math.ceil(screen_width  / bg_width) + 1
            
                    for i in range(0, tiles):
                        screen.blit(bg, (i * bg_width + bg_scroll, 0))
                        
                    bg_scroll -= 0
            
            pipe_group.draw(screen)
            bird_group.draw(screen)
            bird_group.update()

            #draw and scroll the ground
            screen.blit(ground_img, (ground_scroll, 768))  


            #look for collision
            if pygame.sprite.groupcollide(bird_group, pipe_group, False, False) or flappy.rect.top < 0:
                game_over = True
            #once the bird has hit the ground it's game over and no longer flying
            if flappy.rect.bottom >= 768:
                game_over = True
                flying = False

            if flying == True and game_over == False:
                    
                
                #generate new pipes
                if score<=25:

                        draw_text(str(score), font_2, white, int(screen_width / 2), 50) 
                        
                        time_now = pygame.time.get_ticks()
                        if time_now - last_pipe > pipe_frequency:
                            pipe_height = random.randint(-100, 100)
                            btm_pipe = Pipe(screen_width, int(screen_height / 2) + pipe_height, -1)
                            top_pipe = Pipe(screen_width, int(screen_height / 2) + pipe_height, 1)
                            pipe_group.add(btm_pipe)
                            pipe_group.add(top_pipe)
                            last_pipe = time_now + 1000

                #finish line part       
                else:
                        flag_group.draw(screen)

                        if pygame.sprite.groupcollide(bird_group, flag_group, False, False) or flappy.rect.top < 0:
                                pause = True
                                flying = False
                                game_over = False
                                score = 0
                                finish_player = 1
                                fly_bg.stop()
                                finish_menu()

                        #generate finish flag
                        time_now = pygame.time.get_ticks()
                        if time_now - last_flag > flag_frequency:
                            btm_flag = Flag(screen_width + 100, int(screen_height / 2) + 520, -1)
                            flag_group.add(btm_flag)
                            last_flag = time_now + 5000

                        flag_group.update()
                        
                pipe_group.update()
                        
                
                
                bg_scroll -= scroll_speed
                if abs(bg_scroll) > bg_width:
                    bg_scroll = 0
                    
                ground_scroll -= scroll_speed
                if abs(ground_scroll) > 35:
                    ground_scroll = 0
                    

            #check for game over and reset
            if game_over == True:
                fly_bg.stop()
                if button_restart.draw():
                    game_over = False
                    bg_scroll = 0
                    fly_bg.play()
                    score = reset_game()
                if button_return.draw():
                    run = False
                    flying = False
                    game_over = False
                    score = 0
                    return run
                    


            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type==pygame.KEYDOWN:
                        if event.key==pygame.K_SPACE and flying == True and game_over == False:
                            pause = True
                            pause_menu()
                if event.type == time_event and flying == True and game_over == False:
                    score += 1
                if event.type == pygame.MOUSEBUTTONDOWN and flying == False and game_over == False:
                    flying = True
                
                

            pygame.display.update()

def stage_2():
        global scroll_vel, bg_scroll, ground_scroll, score, flying, game_over, last_saw, last_flag, finish_player, pause

        reset_game()
        game_over = False
        bg_scroll = 0
        finish_player = 0
        fly_bg = mixer.Sound('flying.wav')
        fly_bg.play()
        
        run = True
        while run:
            
            clock.tick(fps)
                
            #draw background
            if flying == False and game_over == False:
                    screen.blit(bg2, (0,0))
            else:
                    tiles = math.ceil(screen_width  / bg_width2) + 1
            
                    for i in range(0, tiles):
                        screen.blit(bg2, (i * bg_width2 + bg_scroll, 0))
                    bg_scroll -= 0

            saw_group.draw(screen)
            bird_group.draw(screen)
            bird_group.update()

            #draw and scroll the ground
            screen.blit(ground_img2, (ground_scroll, 768))

            #look for collision
            if pygame.sprite.groupcollide(bird_group, saw_group, False, False) or flappy.rect.top < 0:
                game_over = True
            #once the bird has hit the ground it's game over and no longer flying
            if flappy.rect.bottom >= 768:
                game_over = True
                flying = False

            if flying == True and game_over == False:
                    
                #generate new saws
                if score<=25:

                        draw_text(str(score), font_2, white, int(screen_width / 2), 50)
                
                        time_now = pygame.time.get_ticks()
                        if time_now - last_saw > saw_frequency:
                            saw_height = random.randint(-100, 100)
                            btm_saw = Saw(screen_width, int(screen_height / 2) + saw_height, -1)
                            top_saw = Saw(screen_width, int(screen_height / 2) + saw_height, 1)
                            saw_group.add(btm_saw)
                            saw_group.add(top_saw)
                            last_saw = time_now + 500
                            
                #finish line part       
                else:
                        flag_group.draw(screen)

                        if pygame.sprite.groupcollide(bird_group, flag_group, False, False) or flappy.rect.top < 0:
                                pause = True
                                flying = False
                                game_over = False
                                score = 0
                                finish_player = 2
                                fly_bg.stop()
                                finish_menu()

                        #generate finish flag
                        time_now = pygame.time.get_ticks()
                        if time_now - last_flag > flag_frequency:
                            btm_flag = Flag(screen_width + 100, int(screen_height / 2) + 520, -1)
                            flag_group.add(btm_flag)
                            last_flag = time_now + 5000

                        flag_group.update()
                        
                saw_group.update()

                bg_scroll -= scroll_speed
                if abs(bg_scroll) > bg_width2:
                    bg_scroll = 0
                    
                ground_scroll -= scroll_speed
                if abs(ground_scroll) > 35:
                    ground_scroll = 0
            

            #check for game over and reset
            if game_over == True:
                fly_bg.stop()
                if button_restart.draw():
                    game_over = False
                    bg_scroll = 0
                    fly_bg.play()
                    score = reset_game()
                if button_return.draw():
                    run = False
                    flying = False
                    game_over = False
                    score = 0
                    return run


            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type==pygame.KEYDOWN:
                        if event.key==pygame.K_SPACE and flying == True and game_over == False:
                            pause = True
                            pause_menu()
                if event.type == time_event and flying == True and game_over == False:
                    score += 1
                if event.type == pygame.MOUSEBUTTONDOWN and flying == False and game_over == False:
                    flying = True
                
                

            pygame.display.update()

def stage_3():
        global scroll_vel, bg_scroll, ground_scroll, score, flying, game_over, last_fire, last_flag, finish_player, pause

        reset_game()
        game_over = False
        bg_scroll = 0
        finish_player = 0
        fly_bg = mixer.Sound('flying.wav')
        fly_bg.play()
        
        run = True
        while run:
            
            clock.tick(fps)
            
            #draw background
            if flying == False and game_over == False:
                    screen.blit(bg3, (0,0))
            else:
                    tiles = math.ceil(screen_width  / bg_width3) + 1
            
                    for i in range(0, tiles):
                        screen.blit(bg3, (i * bg_width3 + bg_scroll, 0))
                    bg_scroll -= 0

            fire_group.draw(screen)
            bird_group.draw(screen)
            bird_group.update()

            #draw and scroll the ground
            screen.blit(ground_img3, (ground_scroll, 778))

            #look for collision
            if pygame.sprite.groupcollide(bird_group, fire_group, False, False) or flappy.rect.top < 0:
                game_over = True
            #once the bird has hit the ground it's game over and no longer flying
            if flappy.rect.bottom >= 768:
                game_over = True
                flying = False

            if flying == True and game_over == False:
                    
                #generate new saws
                if score<=25:

                        draw_text(str(score), font_2, white, int(screen_width / 2), 50)
                
                        time_now = pygame.time.get_ticks()
                        if time_now - last_fire > fire_frequency:
                            fire_height = random.randint(-100, 100)
                            for i in range(100):
                                    fire_gap = random.randrange(100, 1000, 100)
                            btm_fire = Fire(screen_width, int(screen_height / 2) + fire_height, -1)
                            top_fire = Fire(screen_width, int(screen_height / 2) + fire_height, 1)
                            fire_group.add(btm_fire)
                            fire_group.add(top_fire)
                            last_fire = time_now + 1000
                                    
                #finish line part       
                else:
                        flag_group.draw(screen)

                        if pygame.sprite.groupcollide(bird_group, flag_group, False, False) or flappy.rect.top < 0:
                                pause = True
                                flying = False
                                game_over = False
                                score = 0
                                finish_player = 3
                                fly_bg.stop()
                                finish_menu()

                        #generate finish flag
                        time_now = pygame.time.get_ticks()
                        if time_now - last_flag > flag_frequency:
                            btm_flag = Flag(screen_width + 100, int(screen_height / 2) + 520, -1)
                            flag_group.add(btm_flag)
                            last_flag = time_now + 5000

                        flag_group.update()
                        
                fire_group.update()

                bg_scroll -= scroll_speed
                if abs(bg_scroll) > bg_width3:
                    bg_scroll = 0
                ground_scroll -= scroll_speed
                if abs(ground_scroll) > 35:
                    ground_scroll = 0
            

            #check for game over and reset
            if game_over == True:
                fly_bg.stop()
                if button_restart.draw():
                    game_over = False
                    bg_scroll = 0
                    fly_bg.play()
                    score = reset_game()
                if button_return.draw():
                    run = False
                    flying = False
                    game_over = False
                    score = 0
                    return run

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type==pygame.KEYDOWN:
                        if event.key==pygame.K_SPACE and flying == True and game_over == False:
                            pause = True
                            pause_menu()
                if event.type == time_event and flying == True and game_over == False:
                    score += 1
                if event.type == pygame.MOUSEBUTTONDOWN and flying == False and game_over == False:
                    flying = True
                
                

            pygame.display.update()
            
title_animation()


pygame.quit()
