#!/usr/bin/env python3
"""
VS Code Customer Segmentation Launcher
Simple prompt-based launcher for VS Code
"""

import os
import sys

def show_vscode_instructions():
    """Show VS Code running instructions"""
    print("=" * 70)
    print("VS CODE CUSTOMER SEGMENTATION - QUICK START")
    print("=" * 70)
    print()
    print("EASIEST WAY TO RUN:")
    print("1. Press F5 in VS Code")
    print("2. Select 'Run Interactive Customer Segmentation'")
    print("3. Follow the prompts!")
    print()
    print("ALTERNATIVE METHODS:")
    print("- Command Palette: Ctrl+Shift+P -> 'Tasks: Run Task' -> 'Run Interactive Segmentation'")
    print("- Terminal: python run_interactive.py")
    print()
    print("WHAT YOU'LL GET:")
    print("- Interactive prompts to choose analysis type")
    print("- Customer segmentation with K-Means clustering")
    print("- Visual charts and cluster analysis")
    print("- Step-by-step progress updates")
    print()
    print("=" * 70)

def check_setup():
    """Check if everything is set up correctly"""
    print("CHECKING SETUP...")
    
    # Check if data file exists
    if os.path.exists("data/Mall_Customers.csv"):
        print("+ Data file found: data/Mall_Customers.csv")
    else:
        print("- Data file missing: data/Mall_Customers.csv")
        return False
    
    # Check if main files exist
    files_to_check = [
        "main.py",
        "run_interactive.py",
        "src/data_preprocessing.py",
        "src/kmeans_clustering.py",
        "src/visualization.py"
    ]
    
    for file in files_to_check:
        if os.path.exists(file):
            print(f"+ {file}")
        else:
            print(f"- {file} missing")
            return False
    
    # Check VS Code config
    if os.path.exists(".vscode/launch.json"):
        print("+ VS Code debug configuration found")
    else:
        print("- VS Code configuration missing")
        return False
    
    print("\nSETUP LOOKS GOOD!")
    return True

def run_interactive():
    """Run the interactive segmentation"""
    print("\nLAUNCHING INTERACTIVE CUSTOMER SEGMENTATION...")
    print("=" * 50)
    
    try:
        # Import and run the interactive script
        from run_interactive import main
        main()
    except ImportError as e:
        print(f"Import error: {e}")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")
    except Exception as e:
        print(f"Error: {e}")

def main():
    """Main launcher function"""
    show_vscode_instructions()
    
    if not check_setup():
        print("\nSetup incomplete. Please check the missing files.")
        return
    
    print("\n" + "=" * 70)
    print("CHOOSE AN OPTION:")
    print("1. Run Interactive Segmentation Now")
    print("2. Show VS Code Instructions Only")
    print("3. Exit")
    print("=" * 70)
    
    while True:
        try:
            choice = input("\nEnter your choice (1-3): ").strip()
            
            if choice == '1':
                run_interactive()
                break
            elif choice == '2':
                show_vscode_instructions()
                break
            elif choice == '3':
                print("\nGoodbye! Remember: Press F5 in VS Code to run!")
                break
            else:
                print("Please enter 1, 2, or 3")
                
        except KeyboardInterrupt:
            print("\n\nGoodbye! Remember: Press F5 in VS Code to run!")
            break
        except EOFError:
            print("\n\nGoodbye! Remember: Press F5 in VS Code to run!")
            break

if __name__ == "__main__":
    main()
