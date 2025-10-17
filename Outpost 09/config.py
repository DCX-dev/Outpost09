"""
Game Configuration and Constants
"""

# Screen settings
SCREEN_WIDTH = 1400
SCREEN_HEIGHT = 800
FPS = 60

# Network settings
DEFAULT_PORT = 5555
MAX_PLAYERS = 10
MIN_PLAYERS = 4

# Colors - Dark Neon Sci-Fi Theme
SPACE_BLACK = (5, 5, 15)
NEON_BLUE = (0, 150, 255)
NEON_CYAN = (0, 255, 255)
NEON_PINK = (255, 0, 150)
NEON_GREEN = (50, 255, 150)
NEON_PURPLE = (180, 0, 255)
NEON_ORANGE = (255, 140, 0)
NEON_YELLOW = (255, 255, 0)
DARK_METAL = (30, 35, 45)
WALL_COLOR = (20, 25, 35)
BROKEN_RED = (255, 50, 50)
FIXED_GREEN = (50, 255, 150)
UI_GRAY = (60, 60, 70)
UI_LIGHT = (100, 100, 120)

# Player colors for cosmetics
PLAYER_COLORS = [
    ("Red", (255, 50, 50)),
    ("Blue", (50, 120, 255)),
    ("Green", (50, 255, 120)),
    ("Pink", (255, 105, 180)),
    ("Orange", (255, 140, 0)),
    ("Yellow", (255, 255, 0)),
    ("Purple", (180, 0, 255)),
    ("Cyan", (0, 255, 255)),
    ("White", (240, 240, 240)),
    ("Black", (40, 40, 40)),
]

# Player hats/cosmetics
PLAYER_HATS = [
    "None",
    "Crown",
    "Beanie",
    "Top Hat",
    "Visor",
    "Headphones",
    "Horns",
    "Halo",
    "Antenna",
]

# Game settings
OXYGEN_START = 100.0
OXYGEN_DRAIN_RATE = 0.01
KILL_COOLDOWN = 20.0  # seconds
VENT_DISABLE_DURATION = 30.0  # seconds
SHERIFF_COOLDOWN = 25.0  # seconds

# Roles
ROLE_CREWMATE = "Crewmate"
ROLE_IMPOSTOR = "Impostor"
ROLE_DETECTIVE = "Detective"
ROLE_SHERIFF = "Sheriff"
ROLE_JUDGE = "Judge"
ROLE_PLAYER = "Player"
ROLE_TRAPPER = "Trapper"
ROLE_VENT_DISABLER = "Vent Disabler"

# Role colors
ROLE_COLORS = {
    ROLE_CREWMATE: NEON_CYAN,
    ROLE_IMPOSTOR: BROKEN_RED,
    ROLE_DETECTIVE: NEON_PURPLE,
    ROLE_SHERIFF: NEON_ORANGE,
    ROLE_JUDGE: NEON_YELLOW,
    ROLE_PLAYER: NEON_GREEN,
    ROLE_TRAPPER: (150, 0, 0),
    ROLE_VENT_DISABLER: (200, 0, 100),
}

# Room names (unique, not Among Us names)
ROOMS = [
    "Command Bridge",
    "Hydroponics Lab",
    "Engine Core",
    "Medical Bay",
    "Cargo Hold",
    "Research Lab",
    "Sleeping Quarters",
    "Galley Kitchen",
    "Observation Deck",
    "Armory",
    "The Court",  # Special room for Judge
    "Communications Hub",
    "Workshop",
    "Storage Bay",
]

