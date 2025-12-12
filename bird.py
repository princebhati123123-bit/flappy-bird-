import pygame as pg  

class Bird(pg.sprite.Sprite):
    def __init__(self):
        super(Bird,self).__init__()
        self.img_list=[pg.transform.scale(pg.image.load("birdup.png").convert_alpha(),(40,30)),
                       pg.transform.scale(pg.image.load("birddown.png").convert_alpha(),(40,30))]
        self.image_index=0
        self.image=self.img_list[self.image_index]
        self.rect=self.image.get_rect(center=(50,100)) 
        self.y_velocity=0
        self.gravity=10
        self.flap_speed=220
        self.anim_counter=0
        self.upate_on=False
    def update(self,dt):
        if self.upate_on:
            self.play_animation()
            self.applygravity(dt)

        if self.rect.y<=0:
            self.rect.y=0
            self.flap_speed=0
    
        elif self.rect.y>=0 and self.flap_speed==0:
            self.flap_speed=220
    def applygravity(self,dt):
        
        self.y_velocity+=self.gravity*dt
        self.rect.y += self.y_velocity
    
    def Flap(self,dt):
        self.y_velocity=-self.flap_speed*dt
    def play_animation(self):
        if self.anim_counter==5:
            self.image=self.img_list[self.image_index]
            if self.image_index==0: self.image_index=1
            else: self.image_index=0
            self.anim_counter=0
        
        self.anim_counter+=1
    def resetPosition(self):
        self.rect.center=(50,100) 
        self.y_velocity=0
        self.anim_counter=0