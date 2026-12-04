# Program to calculate sine, cosine and tangent

import math

angle = 30

# Convert degrees into radians
radian = math.radians(angle)

# Calculate trigonometric values
sine = math.sin(radian)
cosine = math.cos(radian)
tangent = math.tan(radian)

print("Angle:", angle, "degrees")
print("Sine:", sine)
print("Cosine:", cosine)
print("Tangent:", tangent)