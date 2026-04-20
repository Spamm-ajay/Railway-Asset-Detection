#!/usr/bin/env python
"""
Quick launcher for the Railway Asset Detection Streamlit App.
Checks dependencies and launches the app.
"""

import subprocess
import sys
from pathlib import Path

def check_dependencies():
    """Check if all required dependencies are installed."""
    required = ['torch', 'opencv', 'numpy', 'streamlit']
    missing = []
    
    for package in required:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing.append(package)
    
    return missing

def check_model():
    """Check if trained model exists."""
    if not Path("model.pth").exists():
        print("⚠️  Model file 'model.pth' not found!")
        print("Please train the model first:")
        print("  python src/train.py --data_dir dataset --epochs 25 --model_path model.pth")
        return False
    return True

def main():
    print("🚆 Railway Asset Detection & Height Estimation UI")
    print("=" * 50)
    
    # Check dependencies
    print("📦 Checking dependencies...")
    missing = check_dependencies()
    if missing:
        print(f"❌ Missing packages: {', '.join(missing)}")
        print("Install with: pip install -r requirements.txt")
        sys.exit(1)
    print("✅ All dependencies installed")
    
    # Check model
    print("\n📊 Checking model...")
    if not check_model():
        sys.exit(1)
    print("✅ Model found")
    
    # Launch app
    print("\n🚀 Launching Streamlit app...")
    print("The app will open at: http://localhost:8501")
    print("Press Ctrl+C to stop\n")
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"], check=True)
    except KeyboardInterrupt:
        print("\n\nApp stopped.")
        sys.exit(0)
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error launching app: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
