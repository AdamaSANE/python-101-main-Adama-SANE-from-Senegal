# If a runner runs 10 miles in 30 minutes and 30 seconds,
# What is their average speed in kilometers per hour?
# (Tip: 1 mile = 1.6 km)
miles = 10
kilometers = miles * 1.6
minutes = 30
seconds = 30
time_hours = (minutes + seconds / 60) / 60
speed = kilometers / time_hours
print("Vitesse moyenne :", speed, "km/h")