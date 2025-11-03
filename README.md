# Auto Keyboard Presser

A simple automatic keyboard presser for games that presses keys 1, 2, and 3 repeatedly with 1.5 second intervals.

## Setup

1. Install Python 3 (if not already installed)

2. Install dependencies:
```bash
pip3 install -r requirements.txt
```

## Usage

Run the script:
```bash
python3 auto_keypress.py
```

- **Press Enter in the terminal** to toggle the auto keypresser ON/OFF
- **Press CTRL+C** to exit the program

When active, the script will:
- Press key `1`, wait 1.5 seconds
- Press key `2`, wait 1.5 seconds
- Press key `3`, wait 1.5 seconds
- Repeat until stopped

## Requirements

- Python 3.6+
- pyautogui library

## Note

On macOS, you may need to grant accessibility permissions to Terminal/Python in System Preferences > Security & Privacy > Privacy > Accessibility for the script to control the keyboard.

