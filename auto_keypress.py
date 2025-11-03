#!/usr/bin/env python3
"""
Automatic Keyboard Presser for Games
Presses keys 1, 2, and 3 repeatedly with 1.5 second intervals.
Toggle on/off by pressing Enter in terminal.
"""

import time
import threading
import pyautogui

class AutoKeypresser:
    def __init__(self):
        self.running = False
        self.thread = None
        self.lock = threading.Lock()
        # Set up PyAutoGUI
        pyautogui.FAILSAFE = False
        pyautogui.PAUSE = 0
        
    def press_keys(self):
        """Continuously press keys 1, 2, and 3 with 1.5 second intervals"""
        while True:
            with self.lock:
                if not self.running:
                    break
            
            try:
                # Press key 1
                pyautogui.press('1')
                time.sleep(2)
                
                # Check if still running after sleep
                with self.lock:
                    if not self.running:
                        break
                    
                # Press key 2
                pyautogui.press('2')
                time.sleep(2)
                
                # Check if still running after sleep
                with self.lock:
                    if not self.running:
                        break
                    
                # Press key 3
                pyautogui.press('3')
                time.sleep(2)
            except Exception as e:
                print(f"Error: {e}")
                break
    
    def toggle(self):
        """Toggle the auto keypresser on/off"""
        with self.lock:
            if self.running:
                self.running = False
                if self.thread:
                    self.thread.join(timeout=2)
                print("\n[STOPPED] Auto keypresser is now OFF")
                print("Press Enter in this terminal to START again")
            else:
                self.running = True
                self.thread = threading.Thread(target=self.press_keys, daemon=True)
                self.thread.start()
                print("\n[STARTED] Auto keypresser is now ON - Pressing 1, 2, and 3 repeatedly")
                print("Press Enter in this terminal to STOP")

def input_thread():
    """Thread to handle terminal input"""
    global keypresser
    try:
        while True:
            input()  # Wait for Enter key
            keypresser.toggle()
    except EOFError:
        pass

def main():
    global keypresser
    keypresser = AutoKeypresser()
    
    print("=" * 60)
    print("Auto Keyboard Presser for Games")
    print("=" * 60)
    print("Press Enter in this terminal to START/STOP the auto keypresser")
    print("Press CTRL+C to exit")
    print("=" * 60)
    print("\nNOTE: You may need to grant accessibility permissions")
    print("to Terminal in System Preferences > Security & Privacy")
    print("=" * 60)
    print("\nReady! Press Enter to START...")
    
    # Start input thread
    input_handler = threading.Thread(target=input_thread, daemon=True)
    input_handler.start()
    
    try:
        # Keep main thread alive
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\nExiting...")
    finally:
        keypresser.running = False

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting...")
    except Exception as e:
        print(f"Error: {e}")
