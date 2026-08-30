# musical-octo-waffle

open window based on sunset/sunrise
- acutator push and pull the window
- stepper moter control
- limit switches

## controller 
- read limit switch state 
- activate stepper based on time, and sunset/sunrise
- fetch sunrise/sunset data from web for geo location. or light sensor
- current geo location
    - static
    - gps

on sunrise open window
on sunset close window
on ir detection 
    - close window
    - alert

##  Supporting python software packages

- [requests](https://github.com/psf/requests) - used to do web API requests to fetch information, such as sunrise and sunset, weather or other data
- [gps](https://gitlab.com/gpsd/gpsd) - GPS module to poll information from GPSD
- [gpiozero](https://github.com/gpiozero) - GPIO pin library that can be used to send and recieve state data from the gpio pins
- [RPi.GPIO](https://sourceforge.net/projects/raspberry-gpio-python) - GPIO pin library that can be used to send and recieve state data from the gpio pins
- [suntime](https://github.com/SatAgro/suntime) - offline sunset sunrise calcuation library