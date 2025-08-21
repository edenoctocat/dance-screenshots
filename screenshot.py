# a program for taking screenshots of dance moms every few secs
# press 'b' to start taking screenshots, press 'v' to stop

import time
import threading
from datetime import datetime
import os
import sys
import mss
import mss.tools
from pynput.keyboard import Key, Listener

# Screenshot every 2-5 seconds
interval = 0.67 # 1.5x speed
season = input("season: ")
episode = input("episode: ")
counter = int(input("counter: "))
output_path = "/Users/edenreinfurt/Desktop/HEART/screenshots/saved/"

region = {
    "top": 44,      # y-coordinate of top edge
    "left": 0,     # x-coordinate of left edge
    "width": 1440,   # capture width
    "height": 812    # capture height
}

capturing = False
capture_thread = None

def capture_loop():
    global counter

    with mss.mss() as sct:
        while capturing:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{output_path}s{season}e{episode}_{counter}_{timestamp}.png"
            
            sct_img = sct.grab(region)
            mss.tools.to_png(sct_img.rgb, sct_img.size, output=filename)
            
            print(f"Saved {filename}")
            counter += 1
            time.sleep(interval)
    

def on_press(key):
    global capturing, capture_thread
    
    try:
        if key.char == 'b' and not capturing:
            print("starting capture...")
            sys.stdout.write('\a') # makes a sound
            sys.stdout.flush()
            capturing = True
            capture_thread = threading.Thread(target=capture_loop, daemon=True)
            capture_thread.start()
        elif key.char == 'v' and capturing:
            print("stopping capture...")
            sys.stdout.write('\a') # makes a sound
            sys.stdout.flush()
            capturing = False
    except AttributeError:
        pass  # ignore special keys

def on_release(key):
    if key == Key.esc:
        print("Exiting...")
        return False

# Start listening
with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
