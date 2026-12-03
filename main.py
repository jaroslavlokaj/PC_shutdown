from shutdown import calculate_seconds, schedule_shutdown, cancel_shutdown

seconds = calculate_seconds(0,10,0)
print(seconds)

schedule_shutdown(seconds)
input("Press Enter to cancel shutdown...")
cancel_shutdown()
print("Shutdown cancelled")