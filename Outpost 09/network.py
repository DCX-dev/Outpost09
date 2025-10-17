"""
LAN Multiplayer Networking
"""

import socket
import pickle
import threading
from config import *

class Network:
    """Handle client-side networking"""
    def __init__(self):
        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.connected = False
        self.player_id = None
        
    def connect(self, host, port=DEFAULT_PORT):
        """Connect to server"""
        try:
            self.client.connect((host, port))
            self.connected = True
            # Receive player ID from server
            data = self.client.recv(4096)
            if data:
                response = pickle.loads(data)
                self.player_id = response.get('player_id')
            return True
        except Exception as e:
            print(f"Connection error: {e}")
            return False
            
    def send(self, data):
        """Send data to server"""
        try:
            self.client.send(pickle.dumps(data))
        except Exception as e:
            print(f"Send error: {e}")
            
    def receive(self):
        """Receive data from server"""
        try:
            data = self.client.recv(4096 * 4)
            if data:
                return pickle.loads(data)
        except Exception as e:
            print(f"Receive error: {e}")
            return None
            
    def disconnect(self):
        """Disconnect from server"""
        self.connected = False
        self.client.close()

class Server:
    """Handle server-side networking"""
    def __init__(self, host='0.0.0.0', port=DEFAULT_PORT):
        self.host = host
        self.port = port
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.connections = {}
        self.players = {}
        self.next_player_id = 0
        self.running = False
        self.game_state = {
            'state': 'lobby',
            'players': {},
            'game_data': {},
        }
        
    def start(self):
        """Start the server"""
        try:
            self.server.bind((self.host, self.port))
            self.server.listen(MAX_PLAYERS)
            self.running = True
            print(f"Server started on {self.host}:{self.port}")
            
            # Get and print local IP
            hostname = socket.gethostname()
            local_ip = socket.gethostbyname(hostname)
            print(f"Local IP: {local_ip}")
            
            # Start accepting connections in a thread
            thread = threading.Thread(target=self.accept_connections)
            thread.daemon = True
            thread.start()
            
            return local_ip
        except Exception as e:
            print(f"Server start error: {e}")
            return None
            
    def accept_connections(self):
        """Accept incoming connections"""
        while self.running:
            try:
                conn, addr = self.server.accept()
                print(f"New connection from {addr}")
                
                player_id = self.next_player_id
                self.next_player_id += 1
                
                self.connections[player_id] = conn
                self.players[player_id] = {
                    'id': player_id,
                    'addr': addr,
                    'name': f'Player {player_id + 1}',
                    'color': PLAYER_COLORS[player_id % len(PLAYER_COLORS)][1],
                    'hat': 'None',
                    'is_host': player_id == 0,
                }
                
                # Send player ID to client
                conn.send(pickle.dumps({'player_id': player_id}))
                
                # Start thread to handle this client
                thread = threading.Thread(target=self.handle_client, args=(player_id,))
                thread.daemon = True
                thread.start()
                
            except Exception as e:
                if self.running:
                    print(f"Accept connection error: {e}")
                    
    def handle_client(self, player_id):
        """Handle communication with a client"""
        conn = self.connections[player_id]
        
        while self.running:
            try:
                data = conn.recv(4096)
                if not data:
                    break
                    
                message = pickle.loads(data)
                self.process_message(player_id, message)
                
                # Send game state back
                response = self.get_game_state()
                conn.send(pickle.dumps(response))
                
            except Exception as e:
                print(f"Client {player_id} error: {e}")
                break
                
        # Client disconnected
        print(f"Player {player_id} disconnected")
        if player_id in self.connections:
            del self.connections[player_id]
        if player_id in self.players:
            del self.players[player_id]
            
    def process_message(self, player_id, message):
        """Process incoming message from client"""
        msg_type = message.get('type')
        
        if msg_type == 'update_player':
            # Update player data
            player_data = message.get('data', {})
            if player_id in self.players:
                self.players[player_id].update(player_data)
                
        elif msg_type == 'start_game':
            # Host starts the game
            if self.players[player_id].get('is_host'):
                self.start_game()
                
        elif msg_type == 'game_action':
            # In-game action
            action_data = message.get('data', {})
            self.handle_game_action(player_id, action_data)
            
    def start_game(self):
        """Start the game and assign roles"""
        if len(self.players) < MIN_PLAYERS:
            return
            
        # Assign roles
        import random
        player_ids = list(self.players.keys())
        random.shuffle(player_ids)
        
        # Calculate role distribution
        num_impostors = max(1, len(player_ids) // 5)  # 1 impostor per 5 players
        
        # Assign impostor roles
        impostor_roles = [ROLE_TRAPPER, ROLE_VENT_DISABLER]
        for i in range(num_impostors):
            pid = player_ids[i]
            role = impostor_roles[i % len(impostor_roles)] if i > 0 else ROLE_IMPOSTOR
            self.players[pid]['role'] = role
            self.players[pid]['team'] = 'impostor'
            
        # Assign crewmate roles
        crewmate_roles = [ROLE_DETECTIVE, ROLE_SHERIFF, ROLE_JUDGE, ROLE_PLAYER, ROLE_CREWMATE]
        for i in range(num_impostors, len(player_ids)):
            pid = player_ids[i]
            role_idx = (i - num_impostors) % len(crewmate_roles)
            self.players[pid]['role'] = crewmate_roles[role_idx]
            self.players[pid]['team'] = 'crewmate'
            
        # Initialize game state
        self.game_state['state'] = 'role_reveal'
        self.game_state['players'] = self.players.copy()
        print("Game started! Roles assigned.")
        
    def handle_game_action(self, player_id, action_data):
        """Handle in-game actions"""
        # Store action in game state for processing
        if 'actions' not in self.game_state['game_data']:
            self.game_state['game_data']['actions'] = []
        self.game_state['game_data']['actions'].append({
            'player_id': player_id,
            'action': action_data
        })
        
    def get_game_state(self):
        """Get current game state"""
        self.game_state['players'] = self.players.copy()
        return self.game_state
        
    def stop(self):
        """Stop the server"""
        self.running = False
        for conn in self.connections.values():
            conn.close()
        self.server.close()

def get_local_ip():
    """Get local IP address"""
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        return local_ip
    except:
        return "127.0.0.1"

