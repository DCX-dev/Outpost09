"""
Role Definitions and Abilities
"""

from config import *

class Role:
    """Base role class"""
    def __init__(self, name, team, description):
        self.name = name
        self.team = team  # 'crewmate' or 'impostor'
        self.description = description
        self.abilities = []
        
class CrewmateRole(Role):
    """Base crewmate role"""
    def __init__(self, name, description):
        super().__init__(name, 'crewmate', description)
        
class ImpostorRole(Role):
    """Base impostor role"""
    def __init__(self, name, description):
        super().__init__(name, 'impostor', description)

# Define all roles
ROLES_DATA = {
    ROLE_CREWMATE: CrewmateRole(
        ROLE_CREWMATE,
        "Complete tasks and find the impostors!"
    ),
    
    ROLE_DETECTIVE: CrewmateRole(
        ROLE_DETECTIVE,
        "Can examine bodies to get clues about the killer."
    ),
    
    ROLE_SHERIFF: CrewmateRole(
        ROLE_SHERIFF,
        "Can eliminate suspected impostors, but dies if wrong!"
    ),
    
    ROLE_JUDGE: CrewmateRole(
        ROLE_JUDGE,
        "Hosts court trials where players compete in mini-games."
    ),
    
    ROLE_PLAYER: CrewmateRole(
        ROLE_PLAYER,
        "Can participate in court mini-games hosted by the Judge."
    ),
    
    ROLE_IMPOSTOR: ImpostorRole(
        ROLE_IMPOSTOR,
        "Eliminate crewmates and sabotage the outpost!"
    ),
    
    ROLE_TRAPPER: ImpostorRole(
        ROLE_TRAPPER,
        "Can place traps in rooms that slow down crewmates."
    ),
    
    ROLE_VENT_DISABLER: ImpostorRole(
        ROLE_VENT_DISABLER,
        "Can disable vents for 30 seconds with tape!"
    ),
}

def get_role_info(role_name):
    """Get role information"""
    return ROLES_DATA.get(role_name, ROLES_DATA[ROLE_CREWMATE])

def is_impostor(role_name):
    """Check if role is impostor"""
    role = ROLES_DATA.get(role_name)
    return role and role.team == 'impostor'

def get_role_color(role_name):
    """Get role color"""
    return ROLE_COLORS.get(role_name, NEON_CYAN)

