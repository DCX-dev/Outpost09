"""
UI Components - Buttons, Menus, etc.
"""

import pygame
from config import *

class Button:
    """Clickable button with hover effects"""
    def __init__(self, x, y, width, height, text, color=NEON_BLUE, hover_color=NEON_CYAN):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.current_color = color
        self.font = pygame.font.Font(None, 36)
        self.hovered = False
        self.enabled = True
        
    def draw(self, screen):
        # Draw button background
        if not self.enabled:
            color = UI_GRAY
        else:
            color = self.hover_color if self.hovered else self.color
            
        # Outer glow effect when hovered
        if self.hovered and self.enabled:
            glow_rect = self.rect.inflate(10, 10)
            pygame.draw.rect(screen, color, glow_rect, border_radius=10)
        
        # Main button
        pygame.draw.rect(screen, DARK_METAL, self.rect, border_radius=8)
        pygame.draw.rect(screen, color, self.rect, 3, border_radius=8)
        
        # Button text
        text_color = (150, 150, 150) if not self.enabled else (255, 255, 255)
        text_surface = self.font.render(self.text, True, text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
        
    def update(self, mouse_pos):
        self.hovered = self.rect.collidepoint(mouse_pos) and self.enabled
        
    def is_clicked(self, mouse_pos, mouse_clicked):
        return self.enabled and self.hovered and mouse_clicked

class InputBox:
    """Text input box"""
    def __init__(self, x, y, width, height, default_text=""):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = default_text
        self.font = pygame.font.Font(None, 32)
        self.active = False
        self.color_inactive = NEON_BLUE
        self.color_active = NEON_CYAN
        self.color = self.color_inactive
        
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)
            self.color = self.color_active if self.active else self.color_inactive
            
        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_RETURN:
                self.active = False
                self.color = self.color_inactive
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            else:
                if len(self.text) < 15:  # Max length
                    self.text += event.unicode
                    
    def draw(self, screen):
        # Background
        pygame.draw.rect(screen, DARK_METAL, self.rect, border_radius=5)
        pygame.draw.rect(screen, self.color, self.rect, 2, border_radius=5)
        
        # Text
        text_surface = self.font.render(self.text, True, (255, 255, 255))
        screen.blit(text_surface, (self.rect.x + 10, self.rect.y + 10))
        
        # Cursor
        if self.active:
            cursor_x = self.rect.x + 10 + text_surface.get_width() + 2
            pygame.draw.line(screen, (255, 255, 255), 
                           (cursor_x, self.rect.y + 8), 
                           (cursor_x, self.rect.y + self.rect.height - 8), 2)

class CosmeticSelector:
    """Selector for colors and hats"""
    def __init__(self, x, y, items, title, item_type="color"):
        self.x = x
        self.y = y
        self.items = items
        self.title = title
        self.item_type = item_type
        self.selected = 0
        self.font = pygame.font.Font(None, 24)
        self.title_font = pygame.font.Font(None, 28)
        
    def draw(self, screen):
        # Title
        title_surface = self.title_font.render(self.title, True, NEON_CYAN)
        screen.blit(title_surface, (self.x, self.y))
        
        # Items
        item_y = self.y + 40
        if self.item_type == "color":
            for i, (name, color) in enumerate(self.items):
                x_pos = self.x + (i % 5) * 60
                y_pos = item_y + (i // 5) * 60
                
                # Draw color circle
                pygame.draw.circle(screen, color, (x_pos + 20, y_pos + 20), 20)
                
                # Selection outline
                if i == self.selected:
                    pygame.draw.circle(screen, NEON_YELLOW, (x_pos + 20, y_pos + 20), 24, 3)
        else:
            # For hats, show text list
            for i, hat in enumerate(self.items):
                y_pos = item_y + i * 30
                color = NEON_YELLOW if i == self.selected else (180, 180, 180)
                text = self.font.render(hat, True, color)
                screen.blit(text, (self.x, y_pos))
                
    def handle_click(self, mouse_pos):
        item_y = self.y + 40
        if self.item_type == "color":
            for i in range(len(self.items)):
                x_pos = self.x + (i % 5) * 60
                y_pos = item_y + (i // 5) * 60
                
                # Check if clicked on color circle
                dist = ((mouse_pos[0] - (x_pos + 20))**2 + (mouse_pos[1] - (y_pos + 20))**2)**0.5
                if dist <= 20:
                    self.selected = i
                    return True
        else:
            for i in range(len(self.items)):
                y_pos = item_y + i * 30
                if self.x <= mouse_pos[0] <= self.x + 200 and y_pos <= mouse_pos[1] <= y_pos + 30:
                    self.selected = i
                    return True
        return False

class PlayerListDisplay:
    """Display connected players in lobby"""
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.font = pygame.font.Font(None, 28)
        self.title_font = pygame.font.Font(None, 32)
        
    def draw(self, screen, players):
        # Background
        pygame.draw.rect(screen, DARK_METAL, self.rect, border_radius=10)
        pygame.draw.rect(screen, NEON_BLUE, self.rect, 2, border_radius=10)
        
        # Title
        title = self.title_font.render(f"Players ({len(players)}/{MAX_PLAYERS})", True, NEON_CYAN)
        screen.blit(title, (self.rect.x + 20, self.rect.y + 15))
        
        # Player list
        y = self.rect.y + 60
        for player in players:
            # Player color circle
            pygame.draw.circle(screen, player['color'], (self.rect.x + 30, y + 12), 12)
            
            # Player name
            name_text = self.font.render(player['name'], True, (255, 255, 255))
            screen.blit(name_text, (self.rect.x + 55, y))
            
            # Host indicator
            if player.get('is_host', False):
                host_text = self.font.render("[HOST]", True, NEON_YELLOW)
                screen.blit(host_text, (self.rect.x + 200, y))
            
            y += 35

