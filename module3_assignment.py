
# Ask the user for the current time
current_time = int(input("Enter the current time (0-23): "))

# Ask how many hours to wait for the alarm
hours_to_wait = int(input("Enter the number of hours to wait: "))

# Calculate the alarm time using modulo
alarm_time = (current_time + hours_to_wait) % 24

# Display the alarm time
print("The alarm will go off at:", alarm_time, "hours")
