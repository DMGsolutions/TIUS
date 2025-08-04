#!/usr/bin/env python3
"""
Build script for Budget Manager executable
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path

def build_executable():
    """Build the executable using PyInstaller"""
    
    # Current directory (budget_manager)
    current_dir = Path.cwd()
    parent_dir = current_dir.parent
    app_dir = parent_dir / "App Budget manager"
    
    # PyInstaller command with optimized options
    pyinstaller_cmd = [
        "pyinstaller",
        "--onefile",                    # Single executable file
        "--windowed",                   # No console window (GUI app)
        "--name=BudgetManager",         # Executable name
        "--distpath=../App Budget manager",  # Output to App Budget manager folder
        "main.py"
    ]
    
    print("Building executable with PyInstaller...")
    print("Command:", " ".join(pyinstaller_cmd))
    
    try:
        # Run PyInstaller
        result = subprocess.run(pyinstaller_cmd, check=True, capture_output=True, text=True)
        print("✅ Executable built successfully!")
        
        # Clean up PyInstaller temporary files
        cleanup_files = ["BudgetManager.spec", "build", "dist"]
        for item in cleanup_files:
            item_path = current_dir / item
            if item_path.exists():
                if item_path.is_dir():
                    shutil.rmtree(item_path)
                else:
                    item_path.unlink()
                print(f"🧹 Cleaned up: {item}")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error building executable: {e}")
        if e.stdout:
            print("Output:", e.stdout)
        if e.stderr:
            print("Error:", e.stderr)
        return False

def copy_additional_files():
    """Copy README and other important files"""
    
    current_dir = Path.cwd()
    parent_dir = current_dir.parent
    app_dir = parent_dir / "App Budget manager"
    
    # Files to copy
    files_to_copy = [
        ("README.md", "README.md"),
        ("requirements.txt", "requirements.txt")
    ]
    
    print("\nCopying additional files...")
    
    for src_name, dst_name in files_to_copy:
        src_path = current_dir / src_name
        dst_path = app_dir / dst_name
        
        if src_path.exists():
            shutil.copy2(src_path, dst_path)
            print(f"📄 Copied: {src_name}")
        else:
            print(f"⚠️  File not found: {src_name}")

def create_launch_script():
    """Create a simple launch script"""
    
    current_dir = Path.cwd()
    parent_dir = current_dir.parent
    app_dir = parent_dir / "App Budget manager"
    
    # Create a batch file for easy launching
    batch_content = '''@echo off
echo Starting Budget Manager...
echo.
BudgetManager.exe
if errorlevel 1 (
    echo.
    echo An error occurred while running Budget Manager.
    echo Please make sure all files are present.
    pause
)
'''
    
    batch_path = app_dir / "Launch Budget Manager.bat"
    with open(batch_path, 'w') as f:
        f.write(batch_content)
    
    print("📝 Created launch script: Launch Budget Manager.bat")

def create_user_guide():
    """Create a simple user guide"""
    
    current_dir = Path.cwd()
    parent_dir = current_dir.parent
    app_dir = parent_dir / "App Budget manager"
    
    guide_content = '''# Budget Manager - Quick Start Guide

## How to Run
1. Double-click "BudgetManager.exe" to start the application
2. Or use "Launch Budget Manager.bat" for better error handling

## First Use
1. The application will create a database automatically
2. Start by adding your first transaction using the "➕ Add" button
3. Categorize your transactions (Income/Expenses)
4. Use filters to analyze your data
5. View charts and statistics

## Features
- Add, edit, delete transactions
- Categorize income and expenses  
- Filter by date and category
- View charts and statistics
- Import/Export Excel files
- Manage custom categories

## Support
- Check README.md for detailed documentation
- Make sure all files stay in the same folder
- The application stores data locally in budget_data.db

## Troubleshooting
- If the app doesn't start, try running "Launch Budget Manager.bat"
- Make sure you have all files in the same directory
- Check that you have the necessary permissions to write files

Enjoy managing your budget! 💰
'''
    
    guide_path = app_dir / "Quick Start Guide.txt"
    with open(guide_path, 'w', encoding='utf-8') as f:
        f.write(guide_content)
    
    print("📖 Created: Quick Start Guide.txt")

def main():
    """Main build process"""
    print("🚀 Building Budget Manager Application Package...")
    print("=" * 50)
    
    # Step 1: Build executable
    if not build_executable():
        print("❌ Build failed. Exiting.")
        return False
    
    # Step 2: Copy additional files
    copy_additional_files()
    
    # Step 3: Create launch script
    create_launch_script()
    
    # Step 4: Create user guide
    create_user_guide()
    
    print("\n" + "=" * 50)
    print("✅ Package creation completed successfully!")
    print(f"📁 Your app package is in: App Budget manager/")
    print("\nContents:")
    print("  - BudgetManager.exe (main application)")
    print("  - README.md (full documentation)")
    print("  - Quick Start Guide.txt (quick start instructions)")
    print("  - Launch Budget Manager.bat (launcher script)")
    print("  - requirements.txt (dependencies list)")
    
    return True

if __name__ == "__main__":
    main()
