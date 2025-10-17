"""
Animation System - Kill animations, effects, etc.
"""

import pygame
import math
import random
from config import *

class Animation:
    """Base animation class"""
    def __init__(self, x, y, duration):
        self.x = x
        self.y = y
        self.duration = duration
        self.timer = 0
        self.finished = False
        
    def update(self):
        self.timer += 1
        if self.timer >= self.duration:
            self.finished = True
            
    def draw(self, screen):
        pass

class KillAnimation(Animation):
    """Base class for kill animations"""
    def __init__(self, x, y, kill_type, victim_color):
        super().__init__(x, y, 90)  # 1.5 seconds
        self.kill_type = kill_type
        self.victim_color = victim_color
        self.particles = []

class SnapKillAnimation(KillAnimation):
    """Snap kill animation - neck snap"""
    def __init__(self, x, y, victim_color):
        super().__init__(x, y, "snap", victim_color)
        
    def draw(self, screen):
        progress = self.timer / self.duration
        
        # Draw victim
        pygame.draw.circle(screen, self.victim_color, (int(self.x), int(self.y)), 20)
        
        if progress < 0.3:
            # Initial position
            pass
        elif progress < 0.5:
            # Head tilting
            angle = (progress - 0.3) * 90
            # Draw tilted head
            offset_y = -int(math.sin(angle * 0.1) * 10)
            pygame.draw.circle(screen, self.victim_color, 
                             (int(self.x), int(self.y + offset_y)), 20)
        else:
            # Body falls
            fall_y = int((progress - 0.5) * 100)
            alpha = int((1 - (progress - 0.5) * 2) * 255)
            alpha = max(0, min(255, alpha))
            
            # Create surface for fading
            surf = pygame.Surface((50, 50), pygame.SRCALPHA)
            pygame.draw.circle(surf, (*self.victim_color, alpha), (25, 25), 20)
            screen.blit(surf, (self.x - 25, self.y - 25 + fall_y))
            
            # "SNAP!" text
            if 0.5 < progress < 0.7:
                font = pygame.font.Font(None, 48)
                text = font.render("SNAP!", True, BROKEN_RED)
                screen.blit(text, (self.x - 40, self.y - 60))

class GunKillAnimation(KillAnimation):
    """Gun kill animation"""
    def __init__(self, x, y, victim_color, shooter_x, shooter_y):
        super().__init__(x, y, "gun", victim_color)
        self.shooter_x = shooter_x
        self.shooter_y = shooter_y
        
    def draw(self, screen):
        progress = self.timer / self.duration
        
        if progress < 0.2:
            # Muzzle flash
            flash_size = int((1 - progress / 0.2) * 30)
            pygame.draw.circle(screen, NEON_YELLOW, 
                             (int(self.shooter_x), int(self.shooter_y)), flash_size)
                             
            # Bullet trail
            pygame.draw.line(screen, NEON_YELLOW, 
                           (self.shooter_x, self.shooter_y),
                           (self.x, self.y), 3)
                           
            # "BANG!" text
            font = pygame.font.Font(None, 36)
            text = font.render("BANG!", True, NEON_YELLOW)
            screen.blit(text, (self.shooter_x - 30, self.shooter_y - 40))
            
        # Victim
        victim_alpha = int((1 - progress) * 255)
        victim_alpha = max(0, min(255, victim_alpha))
        
        fall_offset = int(progress * 50)
        surf = pygame.Surface((50, 50), pygame.SRCALPHA)
        pygame.draw.circle(surf, (*self.victim_color, victim_alpha), (25, 25), 20)
        screen.blit(surf, (self.x - 25, self.y - 25 + fall_offset))
        
        # Blood effect (kid-appropriate - just red particles)
        if progress > 0.2:
            for i in range(5):
                particle_angle = (i / 5) * 2 * math.pi
                distance = int((progress - 0.2) * 60)
                px = self.x + math.cos(particle_angle) * distance
                py = self.y + math.sin(particle_angle) * distance
                size = int((1 - progress) * 8)
                if size > 0:
                    pygame.draw.circle(screen, BROKEN_RED, (int(px), int(py)), size)

class KnifeKillAnimation(KillAnimation):
    """Knife kill animation"""
    def __init__(self, x, y, victim_color):
        super().__init__(x, y, "knife", victim_color)
        
    def draw(self, screen):
        progress = self.timer / self.duration
        
        # Draw victim
        pygame.draw.circle(screen, self.victim_color, (int(self.x), int(self.y)), 20)
        
        if progress < 0.4:
            # Knife swoosh
            swoosh_progress = progress / 0.4
            angle = swoosh_progress * math.pi
            
            # Knife (simple line)
            knife_x = self.x - math.cos(angle) * 40
            knife_y = self.y - math.sin(angle) * 40
            
            pygame.draw.line(screen, (180, 180, 180), 
                           (knife_x, knife_y),
                           (knife_x - 20, knife_y - 5), 4)
                           
            # Swoosh effect
            if swoosh_progress > 0.5:
                font = pygame.font.Font(None, 40)
                text = font.render("SLASH!", True, BROKEN_RED)
                screen.blit(text, (self.x - 40, self.y - 60))
        else:
            # Victim falls and fades
            fall_progress = (progress - 0.4) / 0.6
            fall_y = int(fall_progress * 60)
            alpha = int((1 - fall_progress) * 255)
            alpha = max(0, min(255, alpha))
            
            surf = pygame.Surface((50, 50), pygame.SRCALPHA)
            pygame.draw.circle(surf, (*self.victim_color, alpha), (25, 25), 20)
            screen.blit(surf, (self.x - 25, self.y - 25 + fall_y))

class GunshotKillAnimation(KillAnimation):
    """Simple gunshot kill animation"""
    def __init__(self, x, y, victim_color):
        super().__init__(x, y, "gunshot", victim_color)
        
    def draw(self, screen):
        progress = self.timer / self.duration
        
        if progress < 0.15:
            # Flash and sound effect visual
            flash_size = int((1 - progress / 0.15) * 40)
            pygame.draw.circle(screen, NEON_ORANGE, (int(self.x), int(self.y)), flash_size)
            
            font = pygame.font.Font(None, 44)
            text = font.render("POW!", True, NEON_ORANGE)
            screen.blit(text, (self.x - 30, self.y - 60))
        
        # Victim fades and falls
        fall_y = int(progress * 70)
        alpha = int((1 - progress) * 255)
        alpha = max(0, min(255, alpha))
        
        surf = pygame.Surface((50, 50), pygame.SRCALPHA)
        pygame.draw.circle(surf, (*self.victim_color, alpha), (25, 25), 20)
        screen.blit(surf, (self.x - 25, self.y - 25 + fall_y))

class TapeBreakAnimation(Animation):
    """Tape break animation for vent disabler"""
    def __init__(self, x, y):
        super().__init__(x, y, 60)  # 1 second
        self.pieces = []
        
        # Create tape pieces
        for i in range(8):
            angle = random.random() * 2 * math.pi
            speed = random.uniform(2, 5)
            self.pieces.append({
                'angle': angle,
                'speed': speed,
                'rotation': random.uniform(0, 360)
            })
        
    def draw(self, screen):
        progress = self.timer / self.duration
        
        for piece in self.pieces:
            # Calculate position
            distance = piece['speed'] * progress * 50
            px = self.x + math.cos(piece['angle']) * distance
            py = self.y + math.sin(piece['angle']) * distance
            
            # Rotation
            rotation = piece['rotation'] + progress * 720
            
            # Fade out
            alpha = int((1 - progress) * 255)
            alpha = max(0, min(255, alpha))
            
            # Draw tape piece (rectangle)
            surf = pygame.Surface((20, 8), pygame.SRCALPHA)
            pygame.draw.rect(surf, (*NEON_YELLOW, alpha), (0, 0, 20, 8))
            
            # Rotate surface
            rotated = pygame.transform.rotate(surf, rotation)
            rect = rotated.get_rect(center=(int(px), int(py)))
            screen.blit(rotated, rect)
        
        # "SNAP!" text
        if progress < 0.3:
            font = pygame.font.Font(None, 32)
            text = font.render("TAPE BREAK!", True, NEON_YELLOW)
            screen.blit(text, (self.x - 60, self.y - 40))

class RoleRevealAnimation(Animation):
    """Role reveal animation at game start"""
    def __init__(self, role_name, role_color, screen_width, screen_height):
        super().__init__(screen_width // 2, screen_height // 2, 240)  # 4 seconds
        self.role_name = role_name
        self.role_color = role_color
        self.screen_width = screen_width
        self.screen_height = screen_height
        
    def draw(self, screen):
        progress = self.timer / self.duration
        
        # Dark overlay
        overlay = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        overlay_alpha = int(min(progress * 2, 1 - (progress - 0.5) * 2) * 200)
        overlay_alpha = max(0, min(200, overlay_alpha))
        overlay.fill((0, 0, 0, overlay_alpha))
        screen.blit(overlay, (0, 0))
        
        # Role text appears
        if progress > 0.2:
            text_progress = (progress - 0.2) / 0.6
            text_progress = min(1.0, text_progress)
            
            # "Your Role" text
            font_small = pygame.font.Font(None, 48)
            your_role_text = font_small.render("Your Role:", True, (200, 200, 200))
            y_offset = int((1 - text_progress) * 100)
            alpha = int(text_progress * 255)
            
            surf = pygame.Surface(your_role_text.get_size(), pygame.SRCALPHA)
            surf.blit(your_role_text, (0, 0))
            surf.set_alpha(alpha)
            screen.blit(surf, (self.x - your_role_text.get_width() // 2, 
                              self.y - 100 - y_offset))
            
            # Role name
            font_large = pygame.font.Font(None, 96)
            role_text = font_large.render(self.role_name, True, self.role_color)
            
            surf = pygame.Surface(role_text.get_size(), pygame.SRCALPHA)
            surf.blit(role_text, (0, 0))
            surf.set_alpha(alpha)
            screen.blit(surf, (self.x - role_text.get_width() // 2, self.y - 20))
            
            # Glow effect
            if text_progress > 0.5:
                glow_size = int((text_progress - 0.5) * 200)
                glow_surf = pygame.Surface((glow_size * 2, glow_size * 2), pygame.SRCALPHA)
                pygame.draw.circle(glow_surf, (*self.role_color, 30), 
                                 (glow_size, glow_size), glow_size)
                screen.blit(glow_surf, (self.x - glow_size, self.y - glow_size))

def create_kill_animation(kill_type, x, y, victim_color, killer_x=None, killer_y=None):
    """Factory function to create kill animations"""
    if kill_type == "snap":
        return SnapKillAnimation(x, y, victim_color)
    elif kill_type == "gun":
        return GunKillAnimation(x, y, victim_color, killer_x, killer_y)
    elif kill_type == "knife":
        return KnifeKillAnimation(x, y, victim_color)
    elif kill_type == "gunshot":
        return GunshotKillAnimation(x, y, victim_color)
    else:
        return GunshotKillAnimation(x, y, victim_color)

