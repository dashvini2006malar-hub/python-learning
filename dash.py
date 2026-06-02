name="Dashvini" #string
age=20        #int
height=4.9     #float
is_student=True  #bool

print(name)
print("my name is",name)
print("my age is",str(age))

print(type(name))
print(type(age))
print(type(height))
print(type(is_student))

a=10
b=3

print(a+b) #Addition
print(a-b) #Subtraction
print(a*b) #Multiplication
print(a/b) #Division
print(a//b) #Floor division
print(a%b)  #Modulus
print(a**b) #Exponentiation

current=2.0
resistance=10.0

voltage=current*resistance
print(voltage)

import math

print(math.sqrt(16))
print(math.pi)
print(math.cos(0))

# Kinetic Energy Calculator

mass = float(input("Enter mass (kg): "))
velocity = float(input("Enter velocity (m/s): "))

kinetic_energy = 0.5 * mass * velocity ** 2

print(f"Kinetic Energy = {kinetic_energy:.2f} Joules")
# print(kinetic_energy)