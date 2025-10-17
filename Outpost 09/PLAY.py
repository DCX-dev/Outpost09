#!/usr/bin/env python3
"""
Simple launcher for Outpost 09
Double-click this file to play!
"""

import subprocess
import sys
import os

def check_pygame():
    """Check if pygame is installed"""
    try:
        import pygame
        return True
    except ImportError:
        return False

def install_pygame():
    """Install pygame"""
    print("Installing pygame...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pygame==2.5.2"])

def main():
    print("=" * 60)
    print("🚀 OUTPOST 09 - MULTIPLAYER SPACE SOCIAL DEDUCTION")
    print("=" * 60)
    print()
    
    # Check pygame
    if not check_pygame():
        print("⚠️  Pygame not found!")
        response = input("Install pygame now? (y/n): ")
        if response.lower() == 'y':
            try:
                install_pygame()
                print("✅ Pygame installed successfully!")
            except Exception as e:
                print(f"❌ Failed to install pygame: {e}")
                print("Please run: pip install pygame")
                input("Press Enter to exit...")
                return
        else:
            print("Please install pygame manually: pip install pygame")
            input("Press Enter to exit...")
            return
    
    print("✅ All dependencies installed!")
    print()
    print("🎮 Starting game...")
    print()
    print("Controls:")
    print("  - WASD: Move")
    print("  - E: Interact/Tasks")
    print("  - Q: Kill (Impostor)")
    print("  - R: Use Ability")
    print("  - V: Vent (Impostor)")
    print()
    print("=" * 60)
    print()
    
    # Run the game
    try:
        import outpost09
        outpost09.main()
    except Exception as e:
        print(f"❌ Error starting game: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()

