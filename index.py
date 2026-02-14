import tkinter as tk
from datetime import datetime

def update_countdown():
    try:
        # Example target date: Dec 31, 2026, at midnight
        target = datetime(2026, 2, 18, 0, 0, 0)
        now = datetime.now()
        
        remaining = target - now
        
        if remaining.total_seconds() > 0:
            days = remaining.days
            # divmod splits seconds into (hours, remaining_seconds)
            hours, rem = divmod(remaining.seconds, 3600)
            minutes, seconds = divmod(rem, 60)
            
            display_text = f"{days}d {hours}h {minutes}m {seconds}s"
            timer_label.config(text=display_text)
            
            # Refresh every 1 second
            root.after(1000, update_countdown)
        else:
            timer_label.config(text="Time's up!", fg="red")
    except Exception as e:
        timer_label.config(text="Invalid Date Format")

# Simple GUI Setup
root = tk.Tk()
root.title("Real-Time Countdown")
timer_label = tk.Label(root, font=("Helvetica", 20), fg="green")
timer_label.pack(pady=20)

update_countdown()
root.mainloop()

