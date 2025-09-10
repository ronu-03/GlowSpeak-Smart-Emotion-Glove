import tkinter as tk
from tkinter import messagebox
import pyttsx3
import random

# Voice setup
engine = pyttsx3.init()
engine.setProperty('rate', 150)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Use male voice

# Emotion data
emotions = {
    "Happy": {"color": "blue", "emoji": "😄", "text": "I am feeling happy!"},
    "Sad": {"color": "grey", "emoji": "😞", "text": "I am feeling sad."},
    "Angry": {"color": "red", "emoji": "😡", "text": "I am feeling angry!"},
    "Love": {"color": "pink", "emoji": "💕", "text": "I am feeling loved!"},
}

# Function to simulate GSR-based emotion detection
def detect_emotion():
    emotion = random.choice(list(emotions.keys()))
    data = emotions[emotion]

    emotion_label.config(text=emotion, fg=data['color'])
    emoji_label.config(text=data['emoji'], font=("Arial", 40))
    canvas.itemconfig(led, fill=data['color'])

    if led_on.get():
        show_emoji_popup(data['emoji'])
        engine.say(data['text'])
        engine.runAndWait()

# Show emoji in popup
def show_emoji_popup(emoji):
    popup = tk.Toplevel(root)
    popup.geometry("150x100")
    popup.title("Emotion")
    popup.configure(bg="white")
    popup_label = tk.Label(popup, text=emoji, font=("Arial", 40), bg="white")
    popup_label.pack(expand=True)
    popup.after(1500, popup.destroy)  # Auto-close after 1.5 seconds

# Toggle LED display
def toggle_led():
    if led_on.get():
        status_label.config(text="LED is ON")
    else:
        status_label.config(text="LED is OFF")
        canvas.itemconfig(led, fill="white")

# GUI Setup
root = tk.Tk()
root.title("GlowSpeak - Emotion Glove")
root.geometry("400x480")
root.config(bg="white")

# Labels
title = tk.Label(root, text="GlowSpeak - Smart Emotion Glove", font=("Helvetica", 16, "bold"), bg="white")
title.pack(pady=10)

canvas = tk.Canvas(root, width=100, height=100, bg="white", highlightthickness=0)
led = canvas.create_oval(20, 20, 80, 80, fill="white")
canvas.pack(pady=10)

emotion_label = tk.Label(root, text="Emotion", font=("Helvetica", 18), bg="white")
emotion_label.pack(pady=5)

emoji_label = tk.Label(root, text="", bg="white")
emoji_label.pack()

status_label = tk.Label(root, text="LED is OFF", bg="white")
status_label.pack(pady=5)

# Toggle
led_on = tk.BooleanVar()
led_toggle = tk.Checkbutton(root, text="Toggle LED", variable=led_on, command=toggle_led, bg="white")
led_toggle.pack()

# Detect Button
detect_btn = tk.Button(root, text="Detect Emotion", command=detect_emotion, bg="lightblue", font=("Arial", 12))
detect_btn.pack(pady=15)

# Start GUI
root.mainloop()
