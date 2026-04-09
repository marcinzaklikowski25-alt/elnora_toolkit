#!/usr/bin/env python3
"""
ELNORA BAKERY OPERATIONS TOOLKIT
Launcher - Choose between CLI and GUI versions
"""

import sys
import os

def main():
    print("🏪 ELNORA BAKERY OPERATIONS TOOLKIT")
    print("=" * 50)
    print("Choose your interface:")
    print("1. Command Line Interface (CLI)")
    print("2. Graphical User Interface (GUI)")
    print("3. Exit")
    print()

    while True:
        try:
            choice = input("Select option (1-3): ").strip()

            if choice == '1':
                print("Launching CLI version...")
                # Import and run CLI
                import cli
                cli.main_menu()
                break

            elif choice == '2':
                print("Launching GUI version...")
                # Import and run GUI
                from gui import main
                main()
                break

            elif choice == '3':
                print("Goodbye! 👋")
                sys.exit(0)

            else:
                print("Invalid choice. Please select 1, 2, or 3.")

        except KeyboardInterrupt:
            print("\nGoodbye! 👋")
            sys.exit(0)
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)

if __name__ == "__main__":
    main()