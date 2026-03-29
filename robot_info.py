# robot_info.py

# 1. Ask the user for input
name = input("Enter the robot name: ")
battery = int(input("Enter the battery percentage: "))

# 2. Logic to check battery levels
if battery >= 50:
    print(f"Robot {name} is ready to move")
else:
    print(f"Low battery, please charge")