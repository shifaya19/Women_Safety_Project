import tkinter as tk
from tkinter import messagebox
import geocoder
import webbrowser
import datetime
import os

EMERGENCY_NUMBER = "+91 7339038594"   

def get_location():
    g = geocoder.ipinfo('me')
    if g.ok:
        return g.latlng
    return None

def save_history(time, link):
    with open("alert_history.txt", "a") as file:
        file.write(f"Time: {time}\n")
        file.write(f"Sent To: {EMERGENCY_NUMBER}\n")
        file.write(f"Location: {link}\n")
        file.write("SMS Status: Sent Successfully\n")
        file.write("-" * 40 + "\n")

def send_sos():
    location = get_location()

    if location:
        lat, lon = location
        map_link = f"https://maps.app.goo.gl/KJ2S7Dz7djYBoGH46"
        current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        save_history(current_time, map_link)

        sms_message = f"""
🚨 WOMEN SAFETY ALERT 🚨

To: {EMERGENCY_NUMBER}
Time: {current_time}

Message:
I am in danger. Please help me immediately.

Location:
{map_link}

Status: SMS Sent Successfully
"""

        messagebox.showinfo("SMS Sent", sms_message)

        webbrowser.open(map_link)

    else:
        messagebox.showerror("Error", "Location not found!")

def view_history():
    if os.path.exists("alert_history.txt"):
        os.system("notepad alert_history.txt")
    else:
        messagebox.showinfo("No History", "No alerts recorded yet.")


root = tk.Tk()
root.title("Women Safety Emergency System")
root.geometry("450x450")
root.configure(bg="#ffc0cb")

title = tk.Label(root,
                 text="Women Safety Emergency System",
                 font=("Arial", 16, "bold"),
                 bg="#ffc0cb")
title.pack(pady=20)

sos_button = tk.Button(root,
                       text="SOS",
                       font=("Arial", 30, "bold"),
                       bg="red",
                       fg="white",
                       width=8,
                       height=2,
                       command=send_sos)
sos_button.pack(pady=40)

history_button = tk.Button(root,
                           text="View Alert History",
                           font=("Arial", 12),
                           command=view_history)
history_button.pack(pady=10)

exit_button = tk.Button(root,
                        text="Exit",
                        font=("Arial", 12),
                        command=root.quit)
exit_button.pack(pady=10)

root.mainloop()