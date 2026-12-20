
# accept vehicle speed from user
speed = float(input("Speed (km/h): "))

if speed > 60:
    speed_test = speed - 60
    print(f"over the limit by {speed_test:.1f} km/h")
else:
    print("within the limit")
print("Reading saved")