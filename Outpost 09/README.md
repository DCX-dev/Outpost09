# 🚀 Outpost 09 - Multiplayer Space Social Deduction Game

![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)
![Pygame](https://img.shields.io/badge/pygame-2.5.2-green)
![Players](https://img.shields.io/badge/players-4--10-orange)

A thrilling **LAN multiplayer** space survival game where crewmates must complete tasks while impostors sabotage the outpost! Features unique roles, special abilities, kill animations, and a vent system inspired by social deduction games but with original mechanics and rooms.

---

## ✨ Key Features

### 🎮 Multiplayer
- **LAN Network Play** - Host or join games on your local Wi-Fi network
- **4-10 Players** - Dynamic role assignment based on player count
- **Real-time Synchronization** - All players see the same game state

### 🎭 8 Unique Roles

#### **Crewmate Team:**
- **Crewmate** - Complete tasks to win
- **Detective** 🔍 - Examine bodies for clues about the killer
- **Sheriff** 🔫 - Can kill impostors, but dies if wrong!
- **Judge** ⚖️ - Hosts court trials with mini-games
- **Player** 🎯 - Participates in Judge's court games

#### **Impostor Team:**
- **Impostor** 💀 - Classic killer role
- **Trapper** 🕸️ - Places invisible traps that slow crewmates
- **Vent Disabler** 🔧 - Disables vents with tape for 30 seconds

### 🎨 Character Customization
- **10 Colors**: Red, Blue, Green, Pink, Orange, Yellow, Purple, Cyan, White, Black
- **9 Hats**: Crown, Beanie, Top Hat, Visor, Headphones, Horns, Halo, Antenna, or go hatless

### 💥 Kid-Appropriate Kill Animations
- **Snap Kill** - Quick neck snap animation
- **Gun Kill** - Muzzle flash and bullet trail ("BANG!")
- **Knife Kill** - Swoosh slash effect
- **Gunshot Kill** - Quick flash ("POW!")

*All animations are stylized and contain no blood or gore - just visual effects and text!*

### 🗺️ Unique Map - Not Among Us!
**14 Original Rooms:**
1. Command Bridge
2. Hydroponics Lab
3. Engine Core
4. Medical Bay
5. Cargo Hold
6. The Court (Judge's special room)
7. Research Lab
8. Galley Kitchen
9. Observation Deck
10. Armory
11. Communications Hub
12. Storage Bay
13. Workshop
14. Sleeping Quarters

### 🌀 Vent System
- **8 Connected Vents** throughout the outpost
- **Vent Disabler** can tape vents shut for 30 seconds
- **Tape Break Animation** when time expires
- Only impostors can use vents

### ✅ Task System
- **20+ Tasks** scattered across rooms
- Tasks have progress bars (hold E to complete)
- Completing all tasks wins the game for crewmates
- Tasks labeled by room name

### 🕸️ Trap System
- **Trapper** can place invisible traps
- Traps slow crewmates for 3 seconds
- Only visible to impostor team
- Strategic placement is key!

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- Pygame 2.5.2
- Local network (Wi-Fi) for multiplayer

### Install

```bash
# Clone or download the game files
cd "Outpost 09"

# Install dependencies
pip install -r requirements.txt

# Run the game
python outpost09.py
```

---

## 🎮 How to Play

### Starting a Game

#### **Host a Game:**
1. Click "Host Game" from main menu
2. Enter your name
3. Click "Start Server"
4. Share your IP address with other players (displayed on screen)
5. Wait for players to join
6. Click "Start Game" when ready (minimum 4 players)

#### **Join a Game:**
1. Click "Join Game" from main menu
2. Enter your name
3. Enter the host's IP address
4. Click "Connect"
5. Wait in lobby for host to start

### Controls

**Movement:**
- `W/A/S/D` - Move your character

**Actions:**
- `E` - Interact with tasks/objects
- `Q` - Kill nearby player (Impostor only)
- `R` - Use role ability
- `V` - Enter/Exit vent (Impostor only)
- `TAB` - View tasks

### Role Abilities

| Role | Ability Key | Description |
|------|-------------|-------------|
| Trapper | `R` | Place invisible trap at current location |
| Vent Disabler | `R` | Tape shut nearest vent for 30 seconds |
| Sheriff | `R` | Kill suspected impostor (dies if wrong!) |
| Detective | `R` | Examine body for clues |
| Judge | `R` | Host court mini-game |

### Winning Conditions

**Crewmates Win:**
- Complete all tasks
- Eliminate all impostors (via voting or Sheriff)

**Impostors Win:**
- Oxygen reaches 0%
- Eliminate enough crewmates
- Sabotage succeeds

---

## 🎯 Strategy Tips

### For Crewmates
1. **Complete tasks quickly** - They drain oxygen slower
2. **Watch for suspicious behavior** - Players running from bodies, fake tasking
3. **Stick together** in groups for safety
4. **Detective** should examine bodies ASAP
5. **Sheriff** should be careful - wrong kill means death!

### For Impostors
6. **Use vents strategically** - Quick escapes and alibi creation
7. **Kill when alone** - Avoid witnesses
8. **Sabotage tasks** to slow progress
9. **Vent Disabler** - Trap other impostors' escape routes or block crew shortcuts
10. **Trapper** - Place traps in high-traffic areas or escape routes

### For Special Roles
11. **Judge** - Host court games to clear or condemn suspects
12. **Detective** - Share clues but don't reveal yourself to impostors
13. **Trapper** - Trap near tasks or common pathways

---

## 🛠️ Technical Details

### File Structure
```
Outpost 09/
├── outpost09.py      # Main game loop and states
├── config.py         # Game configuration and constants
├── network.py        # LAN multiplayer networking
├── roles.py          # Role definitions and abilities
├── animations.py     # Kill and effect animations
├── game.py           # Game objects (Map, Player, Vents, Tasks, etc.)
├── ui.py             # UI components (Buttons, Menus, etc.)
├── requirements.txt  # Dependencies
└── README.md         # This file
```

### Network Architecture
- **Protocol**: TCP sockets with pickle serialization
- **Server**: Host player runs local server on port 5555
- **Clients**: Connect via host's local IP address
- **Communication**: Client-server architecture (not P2P)

### Performance
- **Resolution**: 1400x800
- **FPS**: 60
- **Network Tick Rate**: Matches game FPS
- **Latency**: < 50ms on good local networks

---

## 🐛 Troubleshooting

### "Can't connect to server"
- Ensure host and clients are on same Wi-Fi network
- Check firewall isn't blocking Python/port 5555
- Verify host's IP address is correct
- Try using host's actual IP, not 127.0.0.1

### "Server won't start"
- Port 5555 might be in use - close other instances
- Check if another application uses port 5555
- Try restarting the game

### "Game is laggy"
- Ensure stable Wi-Fi connection
- Close bandwidth-heavy applications
- Host should have good upload speed
- Max 10 players for best performance

### "Role animations not showing"
- This is normal - animations are brief (1-4 seconds)
- Press SPACE after role reveal to continue

### "Can't place trap/disable vent"
- Check cooldown in top-left corner
- Must be close to vent (for Vent Disabler)
- Trapper can place traps anywhere

---

## 🎨 Customization

### Adding New Hats
Edit `config.py`:
```python
PLAYER_HATS = [
    "None", "Crown", "Beanie", "Your New Hat"
]
```

Then add rendering code in `game.py` `Player.draw_hat()` method.

### Adding New Rooms
Edit `game.py` `Map.create_map()`:
```python
Room("Your Room Name", x, y, width, height)
```

### Adjusting Game Balance
Edit `config.py`:
```python
KILL_COOLDOWN = 20.0  # Seconds between kills
VENT_DISABLE_DURATION = 30.0  # Vent disable time
OXYGEN_DRAIN_RATE = 0.01  # Oxygen depletion speed
```

---

## 🔮 Planned Features

- [ ] Court mini-game system (Judge role)
- [ ] Voting and emergency meetings
- [ ] Voice chat integration
- [ ] More kill animations
- [ ] Additional roles (Medic, Engineer, etc.)
- [ ] Multiple maps
- [ ] Ghost chat for dead players
- [ ] Task variety (mini-games)
- [ ] Cosmetic unlocks and progression
- [ ] Replays and highlights

---

## 🎓 Game Design Philosophy

### Why "Outpost 09" is Different

**Not Just Among Us:**
- ✅ Unique room names and layout
- ✅ Original roles (Trapper, Vent Disabler, Judge)
- ✅ LAN-focused for local gaming sessions
- ✅ Kid-appropriate violence (no gore, stylized effects)
- ✅ Court system for creative trials
- ✅ Customization from the start

**Social Deduction Core:**
- Information asymmetry (roles are hidden)
- Competing objectives (tasks vs. eliminations)
- Trust and deception mechanics
- Real-time decision making
- Communication is key

---

## 📝 Credits

**Created by:** AI Assistant & Xavier Lahens  
**Engine:** Pygame  
**Genre:** Social Deduction / Multiplayer  
**Inspired by:** Social deduction games, space themes  

Special thanks to the Pygame community!

---

## 📄 License

This is an educational/demonstration project. Feel free to:
- Modify and extend for personal use
- Learn from the code
- Host local game nights with friends

Not for commercial distribution without permission.

---

## 🎮 Quick Start Guide

1. **Install**: `pip install -r requirements.txt`
2. **Host**: One player clicks "Host Game"
3. **Join**: Other players use host's IP to "Join Game"
4. **Customize**: Choose your color and hat!
5. **Play**: Complete tasks or eliminate the crew!

---

**Have fun on Outpost 09! 🚀**

*May the best team win... or the best liar!* 😈

---

## 💡 Pro Tips

- **Crewmates**: Visual tasks (others can see you do them) are proof of innocence
- **Impostors**: Fake tasks but know which ones don't exist!
- **Everyone**: Dead players can still complete tasks as ghosts (coming soon)
- **Sheriff**: One-shot ability - make it count!
- **Vent Disabler**: Timing is everything - disable during critical moments

**Remember**: Communication and observation are your best tools! 🔍
