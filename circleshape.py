import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def distance(self,other):
        return ((self.position.x-other.position.x)**(2)+(self.position.y-other.position.y)**(2))**(1/2)
    def radiu(self,other):
        return self.radius + other.radius
    
    def collides_with(self,other):
        if self.distance(other) <= self.radiu(other):
            return True
        return False
