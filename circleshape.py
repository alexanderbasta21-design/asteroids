import pygame

class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius
    
    def collides_with(self, other):
        distance_squared = (self.position - other.position).length_squared()
        radius_sum_squared = (self.radius + other.radius) ** 2
        return distance_squared < radius_sum_squared

    def draw(self, screen):
        pass

    def update(self, dt):
        pass