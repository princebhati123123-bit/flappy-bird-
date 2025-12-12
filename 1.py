import pygame as pg  
import sys,time
from bird import Bird
from pipe import Pipe
pg.init()

class Game:
    def __init__(self):
        #setting window configration
        self.width=500
        self.height=650
        self.scale_factor=1.5
        self.win=pg.display.set_mode((self.width,self.height))
        self.clock=pg.time.Clock()
        self.move_speed=200
        self.start_monitoring=False
        self.score=0
        self.font=pg.font.Font("font.ttf",24)
        self.score_txt=self.font.render("Score=0", True, (150,75,0))
        self.score_txt_rect=self.score_txt.get_rect(center=(80,40))

        self.restart_txt=self.font.render("Restart", True, (0,0,0))
        self.restart_txt_rect=self.restart_txt.get_rect(center=(250,570))
        self.bird=Bird()
        self.is_enter_pressed=False
        self.is_gamestarted=True
        self.pipes=[]
        self.pipe_generate_counter=101
        self.setup_ground_and_background()
        
        self.game_loop()
    def game_loop(self):
         last_time=time.time()
         while True:
             #calculating dt
             new_time=time.time()
             dt=new_time-last_time
             last_time=new_time
             for event in pg.event.get():
                 if event.type == pg.QUIT:
                     pg.quit
                     sys.exit()
                 if(event.type==pg.KEYDOWN and self.is_gamestarted ):
                    if event.key==pg.K_RETURN:
                        self.is_enter_pressed=True
                        self.bird.upate_on=True
                    if event.key==pg.K_SPACE and self.is_enter_pressed :
                        self.bird.Flap(dt) 
                 if event.type==pg.MOUSEBUTTONUP :
                    if self.restart_txt_rect.collidepoint(pg.mouse.get_pos()):
                        self.restartGame()

             self.update_everything(dt)
             self.check_collisions()
             self.check_score()
             self.draw_everything()
             pg.display.update()
             self.clock.tick(60)
    def restartGame(self):
        self.score=0
        self.score_txt=self.font.render("Score=0", True, (150,75,0))
        self.is_enter_pressed=False
        self.is_gamestarted=True
        self.bird.resetPosition()
        self.pipes.clear()
        self.pipe_generate_counter=101
        self.bird.upate_on=False
    def check_collisions(self):
        if len(self.pipes)!=0:
            if  (self.bird.rect.bottom>520): 
                self.bird.upate_on=False
                self.is_enter_pressed=False
                self.is_gamestarted=False
            if ( self.bird.rect.colliderect(self.pipes[0].rect_down)
            or self.bird.rect.colliderect(self.pipes[0].rect_up)) :
                 self.is_enter_pressed=False
                 self.is_gamestarted=False
            
    def check_score(self):
        if len(self.pipes)>0:
            if (self.bird.rect.left>self.pipes[0].rect_up.left and 
            self.bird.rect.right<self.pipes[0].rect_up.right and not self.start_monitoring):
                self.start_monitoring=True
            if self.bird.rect.left>self.pipes[0].rect_up.right and self.start_monitoring:
                self.start_monitoring=False
                self.score+=1
                self.score_txt=self.font.render(f"Score={self.score}", True, (150,75,0))
               
    def update_everything(self,dt):
        if self.is_enter_pressed:
            #moving the ground
            self.ground1_rect.x-=int(self.move_speed*dt)
            self.ground2_rect.x-=int(self.move_speed*dt)

            if self.ground1_rect.right<-1:
                self.ground1_rect.x=self.ground2_rect.right
            if self.ground2_rect.right<0:
                self.ground2_rect.x=self.ground1_rect.right
                #generating the pipes
            if self.pipe_generate_counter>100:
                self.pipes.append(Pipe(self.move_speed))
                self.pipe_generate_counter=0
          
            self.pipe_generate_counter+=1
            #moving the pipes
            for pipe in self.pipes:
                pipe.update(dt)
            #removing pipes
            if len(self.pipes)!=0:
                if self.pipes[0].rect_up.right<0:
                    self.pipes.pop(0)
                 
            #moving the bird
        self.bird.update(dt)
    def draw_everything(self):
        self.win.blit(self.bg_img,(0,-400))
        for pipe in self.pipes:
            pipe.drawPipe(self.win)
        self.win.blit(self.ground1_img,self.ground1_rect)
        self.win.blit(self.ground2_img,self.ground2_rect)     
        self.win.blit(self.bird.image,self.bird.rect)    
        self.win.blit(self.score_txt,self.score_txt_rect)
        if self.is_gamestarted==False:
            self.win.blit(self.restart_txt,self.restart_txt_rect)
    def setup_ground_and_background(self):
        #loading image for background and ground
        self.bg_img=pg.transform.scale(pg.image.load("bg.png").convert(),(500,1000))
        self.ground1_img=pg.transform.scale(pg.image.load("ground.png").convert(),(500,150))
        self.ground2_img=pg.transform.scale(pg.image.load("ground.png").convert(),(500,150))

        self.ground1_rect=self.ground1_img.get_rect()
        self.ground2_rect=self.ground2_img.get_rect()
        self.ground1_rect.x=0
        self.ground2_rect.x=self.ground1_rect.right
        self.ground1_rect.y=520
        self.ground2_rect.y=520
game=Game()