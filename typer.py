import tkinter as tk
import pyautogui
import time

stored_text = ""  # Global variable to hold the text

def store_text():
    global stored_text
    stored_text = text_box.get("1.0", tk.END).strip()
    print("Stored text:", stored_text)

def type_text():
    global stored_text
    if stored_text:
        root.iconify()  # Minimize the window
        time.sleep(1)   # Give time for window to minimize

        # Get screen size and click middle
        screen_width, screen_height = pyautogui.size()
        pyautogui.click(screen_width // 2, screen_height // 2)

        time.sleep(0.3)  # Small pause to ensure focus
        pyautogui.typewrite(stored_text, interval=0.05)  # Type out text
    else:
        print("No text stored yet!")

# Create main window
root = tk.Tk()
root.title("Text Storage GUI")
root.geometry("400x300")

# Text box
text_box = tk.Text(root, height=5, width=40)
text_box.pack(pady=20)

# Buttons
button1 = tk.Button(root, text="Store Text", command=store_text)
button1.pack(pady=10)

button2 = tk.Button(root, text="Type Text", command=type_text)
button2.pack(pady=10)

# Run the app
root.mainloop()
