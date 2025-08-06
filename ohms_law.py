# -*- coding: utf-8 -*-
"""
Created on Wed Aug  6 01:25:48 2025

Assignment for Ohm's Law

@author: Gaxton Okobah
"""


# get inputs from user
I= float(input("Enter the current in amperes: "))

R = float(input("Enter the Resistance in ohms: "))

#Calculate the Voltage using Ohm's law
V = I * R

# Print out the Voltage
print ("The voltage is: ", V, " Volts")