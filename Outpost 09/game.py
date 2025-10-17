"""
Main Game Logic - Map, Players, Tasks, Vents, etc.
"""

import pygame
import math
import random
from config import *
from roles import *
from animations import *

class Vent:
    """Vent object that impostors can use"""
    def __init__(self, x, y, vent_id, connected_vents=None):
        self.x = x
        self.y = y
        self.id = vent_id
        self.connected_vents = connected_vents or []
        self.disabled = False
        self.disable_timer = 0
        self.size = 30
        
    def update(self):
        if self.disabled:
            self.disable_timer -= 1 / FPS
            if self.disable_timer <= 0:
                self.disabled = False
                return True  # Tape broke
        return False
        
    def draw(self, screen):
        if self.disabled:
            # Draw disabled vent with tape
            color = UI_GRAY
            pygame.draw.rect(screen, color, 
                           (self.x - self.size//2, self.y - self.size//2, 
                            self.size, self.size))
            
            # Tape X
            pygame.draw.line(screen, NEON_YELLOW, 
                           (self.x - self.size//2, self.y - self.size//2),
                           (self.x + self.size//2, self.y + self.size//2), 3)
            pygame.draw.line(screen, NEON_YELLOW,
                           (self.x + self.size//2, self.y - self.size//2),
                           (self.x - self.size//2, self.y + self.size//2), 3)
            
            # Timer
            font = pygame.font.Font(None, 20)
            timer_text = font.render(f"{int(self.disable_timer)}s", True, (255, 255, 255))
            screen.blit(timer_text, (self.x - 10, self.y + self.size//2 + 5))
        else:
            # Normal vent
            pygame.draw.rect(screen, NEON_BLUE, 
                           (self.x - self.size//2, self.y - self.size//2, 
                            self.size, self.size))
            pygame.draw.rect(screen, NEON_CYAN, 
                           (self.x - self.size//2, self.y - self.size//2, 
                            self.size, self.size), 2)
            
            # Vent grates
            for i in range(3):
                y = self.y - 10 + i * 10
                pygame.draw.line(screen, SPACE_BLACK,
                               (self.x - self.size//2 + 5, y),
                               (self.x + self.size//2 - 5, y), 2)
    
    def disable(self, duration):
        self.disabled = True
        self.disable_timer = duration

class Task:
    """Task that crewmates must complete"""
    def __init__(self, x, y, task_id, room_name, task_type):
        self.x = x
        self.y = y
        self.id = task_id
        self.room_name = room_name
        self.task_type = task_type
        self.completed = False
        self.progress = 0
        self.size = 35
        
    def draw(self, screen):
        color = FIXED_GREEN if self.completed else NEON_YELLOW
        pygame.draw.rect(screen, color,
                        (self.x - self.size//2, self.y - self.size//2,
                         self.size, self.size), 3)
        
        if not self.completed and self.progress > 0:
            # Progress bar
            bar_height = int((self.progress / 100) * (self.size - 10))
            pygame.draw.rect(screen, NEON_CYAN,
                           (self.x - self.size//2 + 5,
                            self.y + self.size//2 - 5 - bar_height,
                            self.size - 10, bar_height))
    
    def interact(self):
        """Interact with task"""
        if not self.completed:
            self.progress += 2
            if self.progress >= 100:
                self.completed = True
                return True
        return False

class Trap:
    """Trap placed by Trapper role"""
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.active = True
        self.size = 40
        self.triggered = False
        
    def draw(self, screen, show_for_impostor=False):
        if show_for_impostor or self.triggered:
            # Show trap (only visible to impostors or when triggered)
            alpha = 150 if show_for_impostor else 255
            surf = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            pygame.draw.circle(surf, (*BROKEN_RED, alpha), 
                             (self.size, self.size), self.size)
            screen.blit(surf, (self.x - self.size, self.y - self.size))
            
    def check_trigger(self, player_x, player_y):
        """Check if player triggered trap"""
        dist = math.sqrt((player_x - self.x)**2 + (player_y - self.y)**2)
        if dist < self.size:
            self.triggered = True
            return True
        return False

class Room:
    """Room in the outpost"""
    def __init__(self, name, x, y, width, height):
        self.name = name
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.rect = pygame.Rect(x, y, width, height)
        
    def draw(self, screen):
        # Room background
        pygame.draw.rect(screen, DARK_METAL, self.rect)
        pygame.draw.rect(screen, NEON_BLUE, self.rect, 2)
        
        # Room name
        font = pygame.font.Font(None, 24)
        name_text = font.render(self.name, True, NEON_CYAN)
        screen.blit(name_text, (self.x + 10, self.y + 10))
        
    def contains_point(self, x, y):
        return self.rect.collidepoint(x, y)

class Player:
    """Player character"""
    def __init__(self, player_id, name, color, hat):
        self.id = player_id
        self.name = name
        self.color = color
        self.hat = hat
        self.x = SCREEN_WIDTH // 2
        self.y = SCREEN_HEIGHT // 2
        self.speed = 4
        self.size = 20
        self.role = ROLE_CREWMATE
        self.team = 'crewmate'
        self.alive = True
        self.in_vent = False
        self.kill_cooldown = 0
        self.ability_cooldown = 0
        self.tasks_completed = 0
        self.slowed = False
        self.slow_timer = 0
        
    def move(self, dx, dy, rooms, traps):
        """Move player"""
        if self.slowed:
            dx *= 0.5
            dy *= 0.5
            self.slow_timer -= 1 / FPS
            if self.slow_timer <= 0:
                self.slowed = False
        
        new_x = self.x + dx * self.speed
        new_y = self.y + dy * self.speed
        
        # Boundary check
        if 50 < new_x < SCREEN_WIDTH - 50:
            self.x = new_x
        if 50 < new_y < SCREEN_HEIGHT - 50:
            self.y = new_y
            
        # Check trap collision
        if self.team == 'crewmate':
            for trap in traps:
                if trap.active and trap.check_trigger(self.x, self.y):
                    self.slowed = True
                    self.slow_timer = 3.0  # 3 seconds slow
                    trap.active = False
        
    def update(self):
        """Update player state"""
        if self.kill_cooldown > 0:
            self.kill_cooldown -= 1 / FPS
        if self.ability_cooldown > 0:
            self.ability_cooldown -= 1 / FPS
            
    def draw(self, screen):
        if not self.alive or self.in_vent:
            return
            
        # Player body
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size)
        pygame.draw.circle(screen, NEON_CYAN, (int(self.x), int(self.y)), self.size, 2)
        
        # Hat
        self.draw_hat(screen)
        
        # Name
        font = pygame.font.Font(None, 20)
        name_text = font.render(self.name, True, (255, 255, 255))
        screen.blit(name_text, (self.x - name_text.get_width()//2, self.y - 40))
        
        # Slow effect
        if self.slowed:
            # Draw slow icon
            pygame.draw.circle(screen, BROKEN_RED, (int(self.x), int(self.y) + 30), 8)
            font_small = pygame.font.Font(None, 16)
            slow_text = font_small.render("SLOW", True, BROKEN_RED)
            screen.blit(slow_text, (self.x - 15, self.y + 35))
    
    def draw_hat(self, screen):
        """Draw player hat"""
        if self.hat == "Crown":
            # Yellow crown
            points = [
                (self.x - 15, self.y - 15),
                (self.x - 10, self.y - 25),
                (self.x, self.y - 20),
                (self.x + 10, self.y - 25),
                (self.x + 15, self.y - 15),
            ]
            pygame.draw.polygon(screen, NEON_YELLOW, points)
            
        elif self.hat == "Beanie":
            # Round beanie
            pygame.draw.circle(screen, NEON_PINK, (int(self.x), int(self.y - 20)), 12)
            
        elif self.hat == "Top Hat":
            # Tall hat
            pygame.draw.rect(screen, (50, 50, 50), (self.x - 10, self.y - 35, 20, 20))
            pygame.draw.rect(screen, (50, 50, 50), (self.x - 15, self.y - 15, 30, 5))
            
        elif self.hat == "Visor":
            # Visor/headband
            pygame.draw.rect(screen, NEON_CYAN, (self.x - 18, self.y - 15, 36, 5))
            
        elif self.hat == "Headphones":
            # Headphones
            pygame.draw.circle(screen, (100, 100, 100), (int(self.x - 20), int(self.y - 10)), 8)
            pygame.draw.circle(screen, (100, 100, 100), (int(self.x + 20), int(self.y - 10)), 8)
            pygame.draw.line(screen, (100, 100, 100), (self.x - 15, self.y - 20), 
                           (self.x + 15, self.y - 20), 3)
            
        elif self.hat == "Horns":
            # Devil horns
            points_left = [(self.x - 15, self.y - 15), (self.x - 20, self.y - 25), (self.x - 10, self.y - 20)]
            points_right = [(self.x + 15, self.y - 15), (self.x + 20, self.y - 25), (self.x + 10, self.y - 20)]
            pygame.draw.polygon(screen, BROKEN_RED, points_left)
            pygame.draw.polygon(screen, BROKEN_RED, points_right)
            
        elif self.hat == "Halo":
            # Angel halo
            pygame.draw.circle(screen, NEON_YELLOW, (int(self.x), int(self.y - 28)), 12, 3)
            
        elif self.hat == "Antenna":
            # Antenna
            pygame.draw.line(screen, (150, 150, 150), (self.x, self.y - 20), (self.x, self.y - 35), 2)
            pygame.draw.circle(screen, NEON_GREEN, (int(self.x), int(self.y - 35)), 5)

class DeadBody:
    """Dead body that can be reported"""
    def __init__(self, x, y, player_color, player_name):
        self.x = x
        self.y = y
        self.color = player_color
        self.name = player_name
        self.reported = False
        
    def draw(self, screen):
        if not self.reported:
            # Draw dead body (laying down)
            pygame.draw.ellipse(screen, self.color, 
                              (self.x - 25, self.y - 10, 50, 20))
            pygame.draw.circle(screen, self.color, (int(self.x - 15), int(self.y)), 12)
            
            # "X" eyes
            pygame.draw.line(screen, (255, 255, 255), 
                           (self.x - 18, self.y - 3), (self.x - 12, self.y + 3), 2)
            pygame.draw.line(screen, (255, 255, 255),
                           (self.x - 18, self.y + 3), (self.x - 12, self.y - 3), 2)

class Map:
    """Game map with rooms, vents, tasks"""
    def __init__(self):
        self.rooms = []
        self.vents = []
        self.tasks = []
        self.create_map()
        
    def create_map(self):
        """Create the outpost map layout"""
        # Create rooms
        self.rooms = [
            Room("Command Bridge", 50, 50, 300, 200),
            Room("Hydroponics Lab", 400, 50, 250, 150),
            Room("Engine Core", 700, 50, 280, 180),
            Room("Medical Bay", 1050, 50, 280, 200),
            Room("Cargo Hold", 50, 300, 200, 180),
            Room("The Court", 300, 300, 280, 200),  # Special Judge room
            Room("Research Lab", 630, 280, 240, 180),
            Room("Galley Kitchen", 920, 280, 250, 180),
            Room("Observation Deck", 50, 530, 280, 220),
            Room("Armory", 380, 550, 220, 200),
            Room("Communications Hub", 650, 510, 250, 240),
            Room("Storage Bay", 950, 510, 220, 240),
            Room("Workshop", 1200, 280, 150, 200),
            Room("Sleeping Quarters", 1200, 530, 150, 220),
        ]
        
        # Create vents (connected in pairs/groups)
        self.vents = [
            Vent(200, 150, 0, [1, 2]),  # Command Bridge
            Vent(500, 120, 1, [0, 3]),  # Hydroponics
            Vent(150, 400, 2, [0, 4]),  # Cargo
            Vent(800, 150, 3, [1, 5]),  # Engine
            Vent(450, 600, 4, [2, 6]),  # Armory
            Vent(1150, 150, 5, [3, 7]),  # Medical
            Vent(750, 600, 6, [4, 7]),  # Communications
            Vent(1050, 400, 7, [5, 6]),  # Storage
        ]
        
        # Create tasks
        task_id = 0
        for room in self.rooms:
            if room.name != "The Court":  # Court has no tasks
                num_tasks = random.randint(1, 2)
                for i in range(num_tasks):
                    task_x = room.x + random.randint(50, room.width - 50)
                    task_y = room.y + random.randint(50, room.height - 50)
                    task_type = random.choice(["wiring", "fuel", "scan", "download"])
                    self.tasks.append(Task(task_x, task_y, task_id, room.name, task_type))
                    task_id += 1
    
    def draw(self, screen):
        """Draw the map"""
        # Background
        screen.fill(SPACE_BLACK)
        
        # Grid
        for i in range(0, SCREEN_WIDTH, 50):
            pygame.draw.line(screen, (10, 15, 20), (i, 0), (i, SCREEN_HEIGHT), 1)
        for i in range(0, SCREEN_HEIGHT, 50):
            pygame.draw.line(screen, (10, 15, 20), (0, i), (SCREEN_WIDTH, i), 1)
        
        # Rooms
        for room in self.rooms:
            room.draw(screen)
        
        # Tasks
        for task in self.tasks:
            task.draw(screen)
            
        # Vents
        for vent in self.vents:
            vent.draw(screen)
    
    def get_room_at(self, x, y):
        """Get room at position"""
        for room in self.rooms:
            if room.contains_point(x, y):
                return room
        return None

