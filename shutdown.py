import subprocess

def calculate_seconds(hours, minutes, seconds):
    if hours < 0:
        raise ValueError("Hours cannot be negative")

    if not 0 <= minutes <= 59:
        raise ValueError("Minutes must be in range 0-59")

    if not 0 <= seconds <= 59:
        raise  ValueError("Seconds must be in range 0-59")


    time_in_seconds = (hours * 3600) + (minutes * 60) + seconds

    if time_in_seconds <= 0:
        raise ValueError("Time must be positive")

    return time_in_seconds

def schedule_shutdown(seconds):
    subprocess.run(
        ["shutdown", "/s", "/t", str(seconds)],
        check=True,
        creationflags=subprocess.CREATE_NO_WINDOW
    )

def cancel_shutdown():
    subprocess.run(
        ["shutdown", "/a"],
        check=True,
        creationflags=subprocess.CREATE_NO_WINDOW
    )