#!/usr/bin/env python3
"""
Simple setup script for Hotel Demand Forecasting Project
Cross-platform (Windows, macOS, Linux)
"""

import subprocess
import sys
import os

def run_command(command):
    """Run a command and handle errors."""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr

def main():
    print("🏨 Hotel Demand Forecasting - Simple Setup")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required. Current:", sys.version)
        return
    
    print("✅ Python version:", sys.version.split()[0])
    
    # Create virtual environment
    print("\n📦 Creating virtual environment...")
    success, output = run_command("python -m venv venv")
    if not success:
        print(f"❌ Failed to create venv: {output}")
        return
    
    print("✅ Virtual environment created")
    
    # Determine activation command based on OS
    if os.name == 'nt':  # Windows
        activate_cmd = "venv\\Scripts\\activate"
        pip_cmd = "venv\\Scripts\\pip"
    else:  # macOS/Linux
        activate_cmd = "source venv/bin/activate"
        pip_cmd = "venv/bin/pip"
    
    # Install dependencies
    print("\n📚 Installing dependencies...")
    success, output = run_command(f"{pip_cmd} install -r requirements.txt")
    if not success:
        print(f"❌ Failed to install dependencies: {output}")
        return
    
    print("✅ Dependencies installed")
    
    print("\n🎉 Setup complete!")
    print("\nNext steps:")
    print(f"1. Activate environment: {activate_cmd}")
    print("2. Start Jupyter: jupyter notebook")
    print("3. Open notebooks/01_EDA_Hotel_Bookings.ipynb")
    print("\nHappy forecasting! 📊")

if __name__ == "__main__":
    main()
