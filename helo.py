import math

def trig_values(angle_degrees):
    angle_radians = math.radians(angle_degrees)
    sine_value = math.sin(angle_radians)
    cosine_value = math.cos(angle_radians)
    tangent_value = math.tan(angle_radians)
    
    print("Angle in degrees:", angle_degrees)
    print("Sine:", sine_value)
    print("Cosine:", cosine_value)
    print("Tangent:", tangent_value)

trig_values(45)
