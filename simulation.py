import pygame
import random
import math

# --- 1. Global Constants ---
WIDTH, HEIGHT = 800, 600
FPS = 30

BG_COLOR = (30, 30, 30)
FOOD_COLOR = (0, 255, 0)
POISON_COLOR = (255, 0, 0)
AGENT_COLOR = (0, 150, 255) # Blue

# --- 2. Environment Classes ---
class Particle:
    def __init__(self, color):
        self.x = random.randint(20, WIDTH - 20)
        self.y = random.randint(20, HEIGHT - 20)
        self.color = color
        self.radius = 5

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)

# --- 3. The Agent Class (NEW) ---
class Agent:
    def __init__(self):
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.radius = 8
        self.color = AGENT_COLOR
        self.speed = 5
        self.health = 100
        self.dead = False

    def move(self, direction):
        """0: Up, 1: Down, 2: Left, 3: Right"""
        if direction == 0 and self.y > 0: self.y -= self.speed
        elif direction == 1 and self.y < HEIGHT: self.y += self.speed
        elif direction == 2 and self.x > 0: self.x -= self.speed
        elif direction == 3 and self.x < WIDTH: self.x += self.speed

    def get_sensors(self, foods, poisons):
        """Scans the environment to find the relative X and Y distance to the nearest objects."""
        def find_closest(particles):
            if not particles: return 0, 0 
            # Find the particle with the minimum distance using Pythagoras
            closest = min(particles, key=lambda p: math.hypot(p.x - self.x, p.y - self.y))
            # Return relative distance (dx, dy)
            return closest.x - self.x, closest.y - self.y

        food_dx, food_dy = find_closest(foods)
        poison_dx, poison_dy = find_closest(poisons)
        
        # This 4-value array is our Neural Network Input!
        return [food_dx, food_dy, poison_dx, poison_dy]

    def update(self):
        """Handle internal agent logic per frame."""
        self.health -= 0.5 # Starvation rate
        if self.health <= 0:
            self.dead = True

    def draw(self, surface):
        if not self.dead:
            pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)
            # Draw a small health bar above the agent
            pygame.draw.rect(surface, (255, 255, 255), (self.x - 15, self.y - 15, 30, 4))
            pygame.draw.rect(surface, FOOD_COLOR, (self.x - 15, self.y - 15, max(0, 30 * (self.health / 100)), 4))


# --- 4. The Main Game Engine ---
class GameEnv:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Neuroevolution Survival AI")
        self.clock = pygame.time.Clock()
        self.running = True

        self.foods = [Particle(FOOD_COLOR) for _ in range(40)]
        self.poisons = [Particle(POISON_COLOR) for _ in range(20)]
        
        # Spawn our first test agent
        self.agent = Agent()

    def run(self):
        while self.running:
            # 1. Handle Events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            # 2. Update Logic
            if not self.agent.dead:
                self.agent.update()
                
                # TEMPORARY: Move randomly because it has no brain yet
                random_action = random.randint(0, 3)
                self.agent.move(random_action)

                # Collision check: Food (Gain Health)
                for food in self.foods[:]:
                    if math.hypot(food.x - self.agent.x, food.y - self.agent.y) < self.agent.radius + food.radius:
                        self.agent.health = min(100, self.agent.health + 20)
                        self.foods.remove(food)
                        self.foods.append(Particle(FOOD_COLOR)) # Respawn new food

                # Collision check: Poison (Lose Health)
                for poison in self.poisons[:]:
                    if math.hypot(poison.x - self.agent.x, poison.y - self.agent.y) < self.agent.radius + poison.radius:
                        self.agent.health -= 40
                        self.poisons.remove(poison)
                        self.poisons.append(Particle(POISON_COLOR)) # Respawn new poison

            # 3. Draw Everything
            self.screen.fill(BG_COLOR)
            
            for food in self.foods: food.draw(self.screen)
            for poison in self.poisons: poison.draw(self.screen)
            self.agent.draw(self.screen)

            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()

if __name__ == "__main__":
    env = GameEnv()
    env.run()