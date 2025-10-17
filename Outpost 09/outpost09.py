"""
Outpost 09 - Multiplayer Space Social Deduction Game
Enhanced version with LAN multiplayer, roles, and animations
"""

import pygame
import sys
import random
from config import *
from ui import *
from network import *
from roles import *
from animations import *
from game import *

pygame.init()

class Game:
    """Main game controller"""
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Outpost 09 - Multiplayer")
        self.clock = pygame.time.Clock()
        
        # Game state
        self.state = "main_menu"  # main_menu, host_menu, join_menu, lobby, cosmetics, role_reveal, playing, game_over
        self.running = True
        
        # Networking
        self.network = None
        self.server = None
        self.is_host = False
        
        # Player data
        self.player_name = "Player"
        self.player_color = PLAYER_COLORS[0][1]
        self.player_hat = "None"
        self.player_id = None
        self.my_role = None
        
        # Game data
        self.players = {}
        self.map = Map()
        self.my_player = None
        self.dead_bodies = []
        self.traps = []
        self.animations = []
        self.oxygen = OXYGEN_START
        
        # UI
        self.buttons = {}
        self.input_boxes = {}
        self.cosmetic_selectors = {}
        
        # Fonts
        self.title_font = pygame.font.Font(None, 96)
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        self.setup_main_menu()
        
    def setup_main_menu(self):
        """Setup main menu UI"""
        self.buttons = {
            'host': Button(SCREEN_WIDTH//2 - 150, 300, 300, 60, "Host Game", NEON_BLUE),
            'join': Button(SCREEN_WIDTH//2 - 150, 380, 300, 60, "Join Game", NEON_CYAN),
            'cosmetics': Button(SCREEN_WIDTH//2 - 150, 460, 300, 60, "Customize", NEON_PURPLE),
            'quit': Button(SCREEN_WIDTH//2 - 150, 540, 300, 60, "Quit", BROKEN_RED),
        }
        
    def setup_host_menu(self):
        """Setup host game menu"""
        self.buttons = {
            'start_host': Button(SCREEN_WIDTH//2 - 150, 400, 300, 60, "Start Server", NEON_GREEN),
            'back': Button(SCREEN_WIDTH//2 - 150, 480, 300, 60, "Back", UI_GRAY),
        }
        self.input_boxes = {
            'name': InputBox(SCREEN_WIDTH//2 - 150, 280, 300, 50, "Player 1"),
        }
        
    def setup_join_menu(self):
        """Setup join game menu"""
        self.buttons = {
            'connect': Button(SCREEN_WIDTH//2 - 150, 450, 300, 60, "Connect", NEON_GREEN),
            'back': Button(SCREEN_WIDTH//2 - 150, 530, 300, 60, "Back", UI_GRAY),
        }
        self.input_boxes = {
            'name': InputBox(SCREEN_WIDTH//2 - 150, 250, 300, 50, "Player 1"),
            'ip': InputBox(SCREEN_WIDTH//2 - 150, 330, 300, 50, get_local_ip()),
        }
        
    def setup_cosmetics_menu(self):
        """Setup cosmetics menu"""
        self.buttons = {
            'back': Button(SCREEN_WIDTH//2 - 150, 650, 300, 60, "Back", UI_GRAY),
        }
        self.cosmetic_selectors = {
            'color': CosmeticSelector(150, 150, PLAYER_COLORS, "Choose Color:", "color"),
            'hat': CosmeticSelector(800, 150, PLAYER_HATS, "Choose Hat:", "hat"),
        }
        
    def setup_lobby(self):
        """Setup lobby UI"""
        self.buttons = {
            'start_game': Button(SCREEN_WIDTH - 350, SCREEN_HEIGHT - 100, 300, 60, 
                               "Start Game", NEON_GREEN, NEON_GREEN),
            'leave': Button(50, SCREEN_HEIGHT - 100, 200, 60, "Leave", BROKEN_RED),
        }
        # Only host can start
        if not self.is_host:
            self.buttons['start_game'].enabled = False
            
    def draw_main_menu(self):
        """Draw main menu"""
        self.screen.fill(SPACE_BLACK)
        
        # Background effect
        for i in range(0, SCREEN_WIDTH, 100):
            pygame.draw.line(self.screen, (10, 15, 25), (i, 0), (i, SCREEN_HEIGHT), 1)
        for i in range(0, SCREEN_HEIGHT, 100):
            pygame.draw.line(self.screen, (10, 15, 25), (0, i), (SCREEN_WIDTH, i), 1)
        
        # Title
        title = self.title_font.render("OUTPOST 09", True, NEON_BLUE)
        self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 100))
        
        # Subtitle
        subtitle = self.font.render("Multiplayer Space Deduction", True, NEON_CYAN)
        self.screen.blit(subtitle, (SCREEN_WIDTH//2 - subtitle.get_width()//2, 200))
        
        # Buttons
        for button in self.buttons.values():
            button.draw(self.screen)
            
        # Decorative border
        pygame.draw.rect(self.screen, NEON_BLUE, (30, 30, SCREEN_WIDTH-60, SCREEN_HEIGHT-60), 3)
        
    def draw_host_menu(self):
        """Draw host game menu"""
        self.screen.fill(SPACE_BLACK)
        
        title = self.title_font.render("HOST GAME", True, NEON_BLUE)
        self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 100))
        
        # Name input
        label = self.font.render("Your Name:", True, (200, 200, 200))
        self.screen.blit(label, (SCREEN_WIDTH//2 - 150, 240))
        self.input_boxes['name'].draw(self.screen)
        
        # Info
        if self.is_host and self.server:
            local_ip = get_local_ip()
            info_text = self.small_font.render(f"Server IP: {local_ip}:{DEFAULT_PORT}", 
                                              True, NEON_GREEN)
            self.screen.blit(info_text, (SCREEN_WIDTH//2 - info_text.get_width()//2, 350))
        
        # Buttons
        for button in self.buttons.values():
            button.draw(self.screen)
            
    def draw_join_menu(self):
        """Draw join game menu"""
        self.screen.fill(SPACE_BLACK)
        
        title = self.title_font.render("JOIN GAME", True, NEON_CYAN)
        self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 100))
        
        # Name input
        label = self.font.render("Your Name:", True, (200, 200, 200))
        self.screen.blit(label, (SCREEN_WIDTH//2 - 150, 210))
        self.input_boxes['name'].draw(self.screen)
        
        # IP input
        ip_label = self.font.render("Host IP:", True, (200, 200, 200))
        self.screen.blit(ip_label, (SCREEN_WIDTH//2 - 150, 290))
        self.input_boxes['ip'].draw(self.screen)
        
        # Buttons
        for button in self.buttons.values():
            button.draw(self.screen)
            
    def draw_cosmetics_menu(self):
        """Draw cosmetics customization"""
        self.screen.fill(SPACE_BLACK)
        
        title = self.title_font.render("CUSTOMIZE", True, NEON_PURPLE)
        self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 50))
        
        # Selectors
        for selector in self.cosmetic_selectors.values():
            selector.draw(self.screen)
            
        # Preview
        preview_y = 400
        preview_label = self.font.render("Preview:", True, (200, 200, 200))
        self.screen.blit(preview_label, (SCREEN_WIDTH//2 - 50, preview_y))
        
        # Draw preview player
        preview_player = Player(0, "You", self.player_color, self.player_hat)
        preview_player.x = SCREEN_WIDTH//2
        preview_player.y = preview_y + 100
        preview_player.draw(self.screen)
        
        # Buttons
        for button in self.buttons.values():
            button.draw(self.screen)
            
    def draw_lobby(self):
        """Draw lobby waiting room"""
        self.screen.fill(SPACE_BLACK)
        
        title = self.title_font.render("LOBBY", True, NEON_CYAN)
        self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 50))
        
        # Player list
        player_list = PlayerListDisplay(100, 150, 400, 500)
        player_list.draw(self.screen, list(self.players.values()))
        
        # Game info
        info_x = 600
        info_y = 150
        
        info_texts = [
            "Waiting for players...",
            f"",
            f"Players: {len(self.players)}/{MAX_PLAYERS}",
            f"Minimum: {MIN_PLAYERS} players",
            "",
            "How to Play:",
            "• Crewmates: Complete tasks",
            "• Impostors: Eliminate crew",
            "• Special roles will be assigned",
        ]
        
        for i, text in enumerate(info_texts):
            rendered = self.small_font.render(text, True, (200, 200, 200))
            self.screen.blit(rendered, (info_x, info_y + i * 35))
        
        # Buttons
        for button in self.buttons.values():
            button.draw(self.screen)
            
        # Start game requirements
        if len(self.players) < MIN_PLAYERS:
            warning = self.small_font.render(f"Need {MIN_PLAYERS - len(self.players)} more players!", 
                                            True, BROKEN_RED)
            self.screen.blit(warning, (SCREEN_WIDTH - 350, SCREEN_HEIGHT - 140))
            
    def draw_role_reveal(self):
        """Draw role reveal screen"""
        self.screen.fill(SPACE_BLACK)
        
        # Draw role reveal animation if active
        for anim in self.animations:
            if isinstance(anim, RoleRevealAnimation):
                anim.draw(self.screen)
                
        if not self.animations:
            # Animation finished, show role info
            role_info = get_role_info(self.my_role)
            role_color = get_role_color(self.my_role)
            
            # Role name
            role_text = self.title_font.render(self.my_role, True, role_color)
            self.screen.blit(role_text, (SCREEN_WIDTH//2 - role_text.get_width()//2, 250))
            
            # Description
            desc_text = self.font.render(role_info.description, True, (200, 200, 200))
            self.screen.blit(desc_text, (SCREEN_WIDTH//2 - desc_text.get_width()//2, 350))
            
            # Team
            team = "IMPOSTOR TEAM" if is_impostor(self.my_role) else "CREWMATE TEAM"
            team_color = BROKEN_RED if is_impostor(self.my_role) else NEON_CYAN
            team_text = self.font.render(team, True, team_color)
            self.screen.blit(team_text, (SCREEN_WIDTH//2 - team_text.get_width()//2, 450))
            
            # Continue hint
            hint = self.small_font.render("Press SPACE to continue...", True, (150, 150, 150))
            self.screen.blit(hint, (SCREEN_WIDTH//2 - hint.get_width()//2, SCREEN_HEIGHT - 100))
            
    def draw_game(self):
        """Draw main game"""
        # Draw map
        self.map.draw(self.screen)
        
        # Draw traps (only visible to impostors)
        is_imp = is_impostor(self.my_role) if self.my_role else False
        for trap in self.traps:
            trap.draw(self.screen, show_for_impostor=is_imp)
        
        # Draw dead bodies
        for body in self.dead_bodies:
            body.draw(self.screen)
        
        # Draw players
        for player in self.players.values():
            if player.id != self.player_id:  # Draw others first
                player.draw(self.screen)
        
        # Draw self last (on top)
        if self.my_player:
            self.my_player.draw(self.screen)
            
            # Highlight
            pygame.draw.circle(self.screen, NEON_YELLOW, 
                             (int(self.my_player.x), int(self.my_player.y)), 
                             self.my_player.size + 5, 2)
        
        # Draw animations
        for anim in self.animations:
            anim.draw(self.screen)
        
        # Draw HUD
        self.draw_game_hud()
        
    def draw_game_hud(self):
        """Draw game HUD"""
        # Oxygen bar
        bar_width = 300
        bar_height = 30
        bar_x = SCREEN_WIDTH // 2 - bar_width // 2
        bar_y = 20
        
        pygame.draw.rect(self.screen, DARK_METAL, (bar_x, bar_y, bar_width, bar_height))
        
        oxygen_width = int((self.oxygen / 100) * bar_width)
        if self.oxygen > 50:
            oxygen_color = FIXED_GREEN
        elif self.oxygen > 25:
            oxygen_color = NEON_YELLOW
        else:
            oxygen_color = BROKEN_RED
        pygame.draw.rect(self.screen, oxygen_color, (bar_x, bar_y, oxygen_width, bar_height))
        pygame.draw.rect(self.screen, NEON_BLUE, (bar_x, bar_y, bar_width, bar_height), 2)
        
        oxygen_text = self.font.render(f"O2: {int(self.oxygen)}%", True, (255, 255, 255))
        self.screen.blit(oxygen_text, (bar_x + bar_width//2 - oxygen_text.get_width()//2, bar_y + 2))
        
        # Role info
        if self.my_role:
            role_color = get_role_color(self.my_role)
            role_text = self.small_font.render(f"Role: {self.my_role}", True, role_color)
            self.screen.blit(role_text, (20, 20))
            
        # Tasks completed
        if self.my_player and not is_impostor(self.my_role):
            total_tasks = len(self.map.tasks)
            completed = sum(1 for task in self.map.tasks if task.completed)
            task_text = self.small_font.render(f"Tasks: {completed}/{total_tasks}", 
                                              True, NEON_CYAN)
            self.screen.blit(task_text, (20, 50))
            
        # Cooldowns
        if self.my_player:
            y_offset = 80
            if self.my_player.kill_cooldown > 0:
                cd_text = self.small_font.render(f"Kill CD: {self.my_player.kill_cooldown:.1f}s", 
                                                True, BROKEN_RED)
                self.screen.blit(cd_text, (20, y_offset))
                y_offset += 30
                
            if self.my_player.ability_cooldown > 0:
                cd_text = self.small_font.render(f"Ability CD: {self.my_player.ability_cooldown:.1f}s",
                                                True, NEON_PURPLE)
                self.screen.blit(cd_text, (20, y_offset))
        
        # Controls hint
        controls = "WASD: Move | E: Interact | Q: Kill | R: Ability | TAB: Tasks"
        controls_text = self.small_font.render(controls, True, (100, 100, 100))
        self.screen.blit(controls_text, (SCREEN_WIDTH//2 - controls_text.get_width()//2, 
                                        SCREEN_HEIGHT - 25))
        
    def handle_events(self):
        """Handle pygame events"""
        mouse_pos = pygame.mouse.get_pos()
        mouse_clicked = False
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_clicked = True
                
            # Input boxes
            for input_box in self.input_boxes.values():
                input_box.handle_event(event)
                
            # Keyboard in different states
            if event.type == pygame.KEYDOWN:
                if self.state == "role_reveal":
                    if event.key == pygame.K_SPACE:
                        self.state = "playing"
                        
                elif self.state == "playing":
                    self.handle_game_input(event)
                    
            # Cosmetic selections
            if event.type == pygame.MOUSEBUTTONDOWN and self.state == "cosmetics":
                if self.cosmetic_selectors['color'].handle_click(mouse_pos):
                    self.player_color = PLAYER_COLORS[self.cosmetic_selectors['color'].selected][1]
                if self.cosmetic_selectors['hat'].handle_click(mouse_pos):
                    self.player_hat = PLAYER_HATS[self.cosmetic_selectors['hat'].selected]
        
        # Update buttons
        for button in self.buttons.values():
            button.update(mouse_pos)
            
        # Handle button clicks
        if mouse_clicked:
            self.handle_button_clicks(mouse_pos)
            
    def handle_button_clicks(self, mouse_pos):
        """Handle button clicks based on state"""
        if self.state == "main_menu":
            if self.buttons['host'].is_clicked(mouse_pos, True):
                self.setup_host_menu()
                self.state = "host_menu"
            elif self.buttons['join'].is_clicked(mouse_pos, True):
                self.setup_join_menu()
                self.state = "join_menu"
            elif self.buttons['cosmetics'].is_clicked(mouse_pos, True):
                self.setup_cosmetics_menu()
                self.state = "cosmetics"
            elif self.buttons['quit'].is_clicked(mouse_pos, True):
                self.running = False
                
        elif self.state == "host_menu":
            if self.buttons['start_host'].is_clicked(mouse_pos, True):
                self.start_hosting()
            elif self.buttons['back'].is_clicked(mouse_pos, True):
                self.setup_main_menu()
                self.state = "main_menu"
                
        elif self.state == "join_menu":
            if self.buttons['connect'].is_clicked(mouse_pos, True):
                self.connect_to_server()
            elif self.buttons['back'].is_clicked(mouse_pos, True):
                self.setup_main_menu()
                self.state = "main_menu"
                
        elif self.state == "cosmetics":
            if self.buttons['back'].is_clicked(mouse_pos, True):
                self.setup_main_menu()
                self.state = "main_menu"
                
        elif self.state == "lobby":
            if self.buttons['start_game'].is_clicked(mouse_pos, True):
                if self.is_host and len(self.players) >= MIN_PLAYERS:
                    self.start_game()
            elif self.buttons['leave'].is_clicked(mouse_pos, True):
                self.leave_game()
                
    def start_hosting(self):
        """Start hosting a server"""
        self.player_name = self.input_boxes['name'].text or "Player 1"
        self.is_host = True
        
        # Start server
        self.server = Server()
        local_ip = self.server.start()
        
        if local_ip:
            print(f"Server started! IP: {local_ip}:{DEFAULT_PORT}")
            
            # Connect to own server
            self.network = Network()
            if self.network.connect('127.0.0.1'):
                self.player_id = self.network.player_id
                self.setup_lobby()
                self.state = "lobby"
                
                # Send player info
                self.update_player_info()
        else:
            print("Failed to start server!")
            
    def connect_to_server(self):
        """Connect to a server"""
        self.player_name = self.input_boxes['name'].text or "Player 1"
        host_ip = self.input_boxes['ip'].text
        
        self.network = Network()
        if self.network.connect(host_ip):
            self.player_id = self.network.player_id
            self.setup_lobby()
            self.state = "lobby"
            
            # Send player info
            self.update_player_info()
        else:
            print("Failed to connect to server!")
            
    def update_player_info(self):
        """Send updated player info to server"""
        if self.network and self.network.connected:
            data = {
                'type': 'update_player',
                'data': {
                    'name': self.player_name,
                    'color': self.player_color,
                    'hat': self.player_hat,
                }
            }
            self.network.send(data)
            
    def start_game(self):
        """Start the game (host only)"""
        if self.network and self.is_host:
            data = {'type': 'start_game'}
            self.network.send(data)
            
    def leave_game(self):
        """Leave the game"""
        if self.network:
            self.network.disconnect()
        if self.server:
            self.server.stop()
            
        self.setup_main_menu()
        self.state = "main_menu"
        self.is_host = False
        
    def handle_game_input(self, event):
        """Handle input during gameplay"""
        if event.key == pygame.K_e:
            # Interact with tasks/objects
            self.interact()
        elif event.key == pygame.K_q:
            # Kill (impostor only)
            if is_impostor(self.my_role):
                self.attempt_kill()
        elif event.key == pygame.K_r:
            # Use ability
            self.use_ability()
        elif event.key == pygame.K_v:
            # Enter/exit vent (impostor only)
            if is_impostor(self.my_role) and not self.my_player.in_vent:
                self.enter_vent()
            elif self.my_player.in_vent:
                self.exit_vent()
                
    def interact(self):
        """Interact with tasks"""
        if not self.my_player or not self.my_player.alive:
            return
            
        # Check nearby tasks
        for task in self.map.tasks:
            dist = math.sqrt((self.my_player.x - task.x)**2 + (self.my_player.y - task.y)**2)
            if dist < 50:
                if task.interact():
                    print(f"Task completed in {task.room_name}!")
                return
                
    def attempt_kill(self):
        """Attempt to kill nearby player"""
        if not self.my_player or self.my_player.kill_cooldown > 0:
            return
            
        # Find nearby players
        for player in self.players.values():
            if player.id == self.player_id or not player.alive:
                continue
                
            dist = math.sqrt((self.my_player.x - player.x)**2 + (self.my_player.y - player.y)**2)
            if dist < 60:
                # Kill player
                player.alive = False
                self.my_player.kill_cooldown = KILL_COOLDOWN
                
                # Create kill animation
                kill_types = ["snap", "gun", "knife", "gunshot"]
                kill_type = random.choice(kill_types)
                anim = create_kill_animation(kill_type, player.x, player.y, player.color,
                                            self.my_player.x, self.my_player.y)
                self.animations.append(anim)
                
                # Create dead body
                body = DeadBody(player.x, player.y, player.color, player.name)
                self.dead_bodies.append(body)
                
                print(f"Killed {player.name}!")
                return
                
    def use_ability(self):
        """Use role ability"""
        if not self.my_player or self.my_player.ability_cooldown > 0:
            return
            
        if self.my_role == ROLE_TRAPPER:
            # Place trap
            trap = Trap(self.my_player.x, self.my_player.y)
            self.traps.append(trap)
            self.my_player.ability_cooldown = 15.0
            print("Trap placed!")
            
        elif self.my_role == ROLE_VENT_DISABLER:
            # Disable nearby vent
            for vent in self.map.vents:
                dist = math.sqrt((self.my_player.x - vent.x)**2 + (self.my_player.y - vent.y)**2)
                if dist < 60 and not vent.disabled:
                    vent.disable(VENT_DISABLE_DURATION)
                    self.my_player.ability_cooldown = 25.0
                    print("Vent disabled!")
                    return
                    
        elif self.my_role == ROLE_SHERIFF:
            # Sheriff can kill impostors
            for player in self.players.values():
                if player.id == self.player_id or not player.alive:
                    continue
                    
                dist = math.sqrt((self.my_player.x - player.x)**2 + (self.my_player.y - player.y)**2)
                if dist < 60:
                    # Check if target is impostor
                    if is_impostor(player.role):
                        # Correct kill
                        player.alive = False
                        body = DeadBody(player.x, player.y, player.color, player.name)
                        self.dead_bodies.append(body)
                        print(f"Sheriff eliminated impostor {player.name}!")
                    else:
                        # Wrong kill - sheriff dies
                        self.my_player.alive = False
                        print("Wrong target! Sheriff dies!")
                    
                    self.my_player.ability_cooldown = SHERIFF_COOLDOWN
                    return
                    
    def enter_vent(self):
        """Enter nearby vent"""
        if not self.my_player:
            return
            
        for vent in self.map.vents:
            if vent.disabled:
                continue
            dist = math.sqrt((self.my_player.x - vent.x)**2 + (self.my_player.y - vent.y)**2)
            if dist < 50:
                self.my_player.in_vent = True
                print("Entered vent! Press V to exit or number keys to travel.")
                return
                
    def exit_vent(self):
        """Exit current vent"""
        if self.my_player:
            self.my_player.in_vent = False
            print("Exited vent!")
            
    def update(self):
        """Update game state"""
        # Update animations
        self.animations = [anim for anim in self.animations if not anim.finished]
        for anim in self.animations:
            anim.update()
            
        # Network updates
        if self.network and self.network.connected:
            # Receive game state
            game_state = self.network.receive()
            if game_state:
                self.players = game_state.get('players', {})
                
                # Check for role reveal
                if game_state.get('state') == 'role_reveal' and self.state == 'lobby':
                    # Get my role
                    if self.player_id in self.players:
                        self.my_role = self.players[self.player_id].get('role')
                        
                        # Create my player object
                        player_data = self.players[self.player_id]
                        self.my_player = Player(self.player_id, player_data['name'], 
                                                player_data['color'], player_data['hat'])
                        self.my_player.role = self.my_role
                        self.my_player.team = 'impostor' if is_impostor(self.my_role) else 'crewmate'
                        
                        # Create role reveal animation
                        role_color = get_role_color(self.my_role)
                        anim = RoleRevealAnimation(self.my_role, role_color, 
                                                  SCREEN_WIDTH, SCREEN_HEIGHT)
                        self.animations.append(anim)
                        
                        self.state = 'role_reveal'
                        print(f"Your role: {self.my_role}")
        
        # Update game objects
        if self.state == "playing":
            self.update_game()
            
    def update_game(self):
        """Update gameplay"""
        # Update oxygen
        broken_tasks = sum(1 for task in self.map.tasks if not task.completed)
        drain_mult = 1 + (broken_tasks * 0.02)
        self.oxygen -= OXYGEN_DRAIN_RATE * drain_mult
        
        if self.oxygen <= 0:
            self.oxygen = 0
            print("Oxygen depleted! Impostors win!")
            # TODO: Game over
            
        # Update vents
        for vent in self.map.vents:
            if vent.update():
                # Tape broke animation
                anim = TapeBreakAnimation(vent.x, vent.y)
                self.animations.append(anim)
        
        # Update player
        if self.my_player and self.my_player.alive and not self.my_player.in_vent:
            keys = pygame.key.get_pressed()
            dx = dy = 0
            if keys[pygame.K_a]:
                dx = -1
            if keys[pygame.K_d]:
                dx = 1
            if keys[pygame.K_w]:
                dy = -1
            if keys[pygame.K_s]:
                dy = 1
                
            self.my_player.move(dx, dy, self.map.rooms, self.traps)
            self.my_player.update()
            
            # Send position update
            # TODO: Send to server
            
    def draw(self):
        """Draw based on current state"""
        if self.state == "main_menu":
            self.draw_main_menu()
        elif self.state == "host_menu":
            self.draw_host_menu()
        elif self.state == "join_menu":
            self.draw_join_menu()
        elif self.state == "cosmetics":
            self.draw_cosmetics_menu()
        elif self.state == "lobby":
            self.draw_lobby()
        elif self.state == "role_reveal":
            self.draw_role_reveal()
        elif self.state == "playing":
            self.draw_game()
            
        pygame.display.flip()
        
    def run(self):
        """Main game loop"""
        while self.running:
            self.clock.tick(FPS)
            self.handle_events()
            self.update()
            self.draw()
            
        # Cleanup
        if self.network:
            self.network.disconnect()
        if self.server:
            self.server.stop()
            
        pygame.quit()
        sys.exit()

def main():
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
