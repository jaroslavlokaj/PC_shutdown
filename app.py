
from shutdown import calculate_seconds, schedule_shutdown, cancel_shutdown
import customtkinter as ctk
from tkinter import messagebox
import subprocess
from pathlib import Path

class App(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.title("PC shutdown")
        self.geometry("360x280")
        self.resizable(False, False)

        ctk.set_appearance_mode("dark")
        icon_path = Path(__file__).resolve().parent / "assets" / "icon.ico"
        self.iconbitmap(str(icon_path))

        self.title_label = ctk.CTkLabel(
            self,
            text="PC shutdown",
            font=("Arial", 24, "bold")
        )
        self.title_label.pack(pady=10)

        self.time_frame = ctk.CTkFrame(
            self
        )
        self.time_frame.pack()


        #popis
        self.hours_label = ctk.CTkLabel(
            self.time_frame,
            text="Hours"

        )
        self.hours_label.grid(row=0, column=0, padx=10, pady=5)

        self.minutes_label = ctk.CTkLabel(
            self.time_frame,
            text="Minutes"
        )

        self.minutes_label.grid(row=0, column=1, padx=10, pady=5)

        self.seconds_label = ctk.CTkLabel(
            self.time_frame,
            text="Seconds"
        )

        self.seconds_label.grid(row=0, column=2, padx=10, pady=5)

        #vstupy
        self.hours_entry = ctk.CTkEntry(
            self.time_frame,
            width=80,
            height=35,
            justify="center",
            placeholder_text="0"
        )
        self.hours_entry.grid(row=1, column=0, padx=10, pady=5)

        self.minutes_entry = ctk.CTkEntry(
            self.time_frame,
            width=80,
            height=35,
            justify="center",
            placeholder_text="0"
        )
        self.minutes_entry.grid(row=1, column=1, padx=10, pady=5)

        self.seconds_entry = ctk.CTkEntry(
            self.time_frame,
            width=80,
            height=35,
            justify="center",
            placeholder_text="0"
        )
        self.seconds_entry.grid(row=1, column=2, padx=10, pady=5)

        #tlacitka
        self.schedule_button = ctk.CTkButton(
            self,
            command=self.handle_schedule_shutdown,
            text="Schedule Shutdown",
            width=260,
            height=40,
            fg_color="#2E7D32",
            hover_color="#1B5E20"
        )

        self.schedule_button.pack(pady=(15, 5))

        self.cancel_button = ctk.CTkButton(
            self,
            command=self.handle_cancel_shutdown,
            text="Cancel Shutdown",
            width=260,
            height=40,
            fg_color="#C62828",
            hover_color="#8E0000"
        )

        self.cancel_button.pack(pady=(5, 5))

        self.status_label = ctk.CTkLabel(
            self,
            text="No active timer",
            font=("Arial", 14),
            text_color= "#AAAAAA"
        )

        self.status_label.pack(pady=(5, 5))

    def handle_schedule_shutdown(self):
        try:
            hours = int(self.hours_entry.get() or 0)
            minutes = int(self.minutes_entry.get() or 0)
            seconds = int(self.seconds_entry.get() or 0)

            total_seconds = calculate_seconds(hours, minutes, seconds)

            schedule_shutdown(total_seconds)

            self.status_label.configure(
                text="Shutdown scheduled",
                text_color="#4CAF50"
            )

        except ValueError as e:
            messagebox.showerror(
                "Invalid input",
                str(e),
                parent=self
            )

        except subprocess.CalledProcessError:
            messagebox.showerror(
                "Shutdown error",
                "Unable to schedule shutdown",
                parent=self
            )

    def handle_cancel_shutdown(self):
        try:
            cancel_shutdown()
            self.status_label.configure(
                text="Shutdown cancelled",
                text_color="#AAAAAA"
            )
        except subprocess.CalledProcessError:
            messagebox.showerror(
                "Cancellation error",
                "Unable to cancel shutdown",
                parent=self
            )