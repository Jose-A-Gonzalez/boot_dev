import pygame
from constants import *
from circleshape import CircleShape 
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
        
    
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius, LINE_WIDTH)

    # def move(self,dt):
    #     unit_vector = pygame.Vector2(0, -1)
    #     # rotated_with_speed_vector = unit_vector * (dt * self.velocity)
    #     self.position += unit_vector + (self.velocity * dt)
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return 
        if self.radius > ASTEROID_MIN_RADIUS:
            log_event("asteroid_split")
            random_angle = random.uniform(20,50)
            new_asteroid_direction = self.velocity.rotate(random_angle)
            second_new_asteroid_direction = self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid_instance = Asteroid(self.position.x,self.position.y,new_radius)
            new_asteroid_instance.velocity = new_asteroid_direction * 1.2
            second_new_asteroid_instance = Asteroid(self.position.x,self.position.y,new_radius)
            second_new_asteroid_instance.velocity = second_new_asteroid_direction



    def update(self,dt):
        # self.position += (0,(-dt*self.velocity))
        # self.move(dt)
        #  self.position += (self.velocity * dt)
        self.position += (self.velocity * dt)
    
        