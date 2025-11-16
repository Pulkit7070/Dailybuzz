"""
DailyBuzz - News & Jobs Aggregator
Main entry point for the application.

To run the app, use:
    streamlit run src/ui_app.py

Or simply:
    python main.py
"""
import subprocess
import sys
import os

if __name__ == "__main__":
    # Get the directory of this file
    app_dir = os.path.dirname(os.path.abspath(__file__))
    ui_file = os.path.join(app_dir, "src", "ui_app.py")
    
    # Run Streamlit
    subprocess.run([sys.executable, "-m", "streamlit", "run", ui_file])

