"""
Python 3.13.0 script to convert temperatures between Celsius and Fahrenheit.
"""
from colorama import Style, Fore
import numpy as np

def centigrade_to_fahrenheit(celsius:float) -> float:
    """Converts a temperature from Celsius to Fahrenheit."""
    return (celsius * 9.0/5.0) + 32.0

def fahrenheit_to_centigrade(fahrenheit:float) -> float:
    """Converts a temperature from Fahrenheit to Celsius."""
    return (fahrenheit - 32.0) * 5.0/9.0

if __name__ == "__main__":
    """Script to convert temperatures between Celsius and Fahrenheit."""
    celcius_temps = list(np.arange(-50,101,0.1)) # -50, -40, -30, ... , 80, 90, 100
    celcius_temps.append(37) # add 37ºC, human body temperature of 98.6ºF
    celcius_temps.append(98.6)

    for cent in sorted(celcius_temps):
        print(f'{Fore.LIGHTGREEN_EX}{Style.BRIGHT}' if cent==37 else f'{Style.RESET_ALL}', end='')


        print(f"{cent:>5.2f}º centigrade (or celcius) is {centigrade_to_fahrenheit(float(cent*1.0)):>5.2f}º fahrenheit")
        # print(f"{cent:>3}º fahrenheit is {fahrenheit_to_centigrade(float(cent*1.0)):>5.2f}º celcius")
