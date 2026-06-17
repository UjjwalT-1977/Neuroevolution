import pygame
import random

# --- 1. Global Constants ---
WIDTH, HEIGHT = 800, 600
FPS = 30

# Colors (RGB format)
BG_COLOR = (30, 30, 30)      # Dark Grey
FOOD_COLOR = (0, 255, 0)     # Green
POISON_COLOR = (255, 0, 0)   # Red

# --- 2. Environment Classes ---
class Particle:
    """A simple class to represent static objects like Food and Poison."""
    def __init__(self, color):
        # Spawn at a random x and y coordinate within the window
        self.x = random.randint(20, WIDTH - 20)
        self.y = random.randint(20, HEIGHT - 20)
        self.color = color
        self.radius = 5

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (self.x, self.y), self.radius)

# --- 3. The Main Game Engine ---
class GameEnv:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Neuroevolution Survival AI")
        self.clock = pygame.time.Clock()
        self.running = True

        # Create initial batches of food and poison
        self.foods = [Particle(FOOD_COLOR) for _ in range(40)]
        self.poisons = [Particle(POISON_COLOR) for _ in range(20)]

    def run(self):
        """The main simulation loop."""
        while self.running:
            # 1. Handle Events (like closing the window)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            # 2. Update Logic (Empty for now, agents will move here in Phase 2)

            # 3. Draw Everything
            self.screen.fill(BG_COLOR) # Clear the screen each frame
            
            for food in self.foods:
                food.draw(self.screen)
            for poison in self.poisons:
                poison.draw(self.screen)

            pygame.display.flip() # Update the full display Surface to the screen
            self.clock.tick(FPS)  # Maintain 30 frames per second

        pygame.quit()

# --- 4. Execution ---
if __name__ == "__main__":
    env = GameEnv()
    env.run()