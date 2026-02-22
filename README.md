# apc-79xx-salvage
Information on salvaging parts such as i2c relay boards from APC 79xx PDUs - understanding, reusing, reducing waste

# Goals
The information here is provided and maintained with the following goals, in no particular order:
 - Enable re-use of parts salvaged from APC 79XX-series PDUs, such as the AP7990, AP7930, and many others
 - Provide information in an application-indepdent manner, and call out application-specific explanations if present
 - Encourage collection of parts from datacenter/industrial e-waste

# AP79xx Theory of Operation

The system consists of 3 types of modules, referred to as the following:
 - Power supply - consists of two switch-mode power supplies and a section with one or more current transfomrers (CTs) for monitoring power flow
 - Relay Board - each board contains 8 relays that operate independently, taking independent from an I2C interface present at the bottom of the board
 - Embedded control system - microcontroller-based, typically containing a 10/100 Ethernet interface and RS-232 serial interface.  This module ties tog

The control system provides multiple IP and serial-based interfaces to monitor the distribution of power to end network and computer systems.  Many models of AP79xx allow for switching of the output ports on/off based on inputs from interactive (web UI, SSH/Telnet) or programmatic (onboard scheduling, SNMPv1/3) sources.  The system also provides power consumption data from its onboard current transformer(s), via these same interfaces.


The embedded control system communicates via I2C to one or more relay boards.  The addressing schema of the daisy-chained banks is not yet known.

The embedded control system and relay boards are connected via 10-pin (2x5) ribbon cable.  Each relay board has headers at each end, allowing the power and data bus to be passed through

Each relay is SPST, typically rated for 20A @ 250V.  One leg of the coil is connected directly to +24V.

The relay boards use a PCF8574 I2C I/O expander to activate 8 independent outputs.  The output passes from the PCF8574, through a NOR-based inverter, to a NPN transistor that activates the ground side of the associated relay coil.


# Header Pinout
![Header Pinout](img/apc-79xx-relay-board-header.jpg)

# Pinout Markup
Below is the pinout of the 3 main ICs, marked with labels to show how they are interconnected from header to I/O expander to NOR gates/inverters to coil drivers
![Header Pinout](img/apc-79xx-relay-markup-i2c-pinout.jpg)


# Components

I2C Remote I/O Expander IC:
 - Texas Instruments PCF8574
 - NXP PCF8574

Quad dual-input NOR gate IC:
 - ONSemi AC02G - MC74AC02
 - Fairchild 74AC02

# Example Code
This repository contains extremely basic code examples.  Rather than use raw I2C, the example code uses the python package `pcf8574` to simplify interaction.

The main code provided is a helper function that takes one or more values or pins and sets the output accordingly

The code makes use of resources from two packages:
- Apt/Yum or equivalent `i2c-tools` (`sudo apt-get install i2c-tools`)
- pypi `pcf8574`  (`python3 -m pip install pcf8574`, suggested to run this from a virtual environment instead of using root to install in the main system: `python3 -m venv ap79xx; source ap79xx/bin/activate; python3 -m pip install pcf8574`)

# Useful Resources
https://www.instructables.com/Control-Any-Devices-Using-Raspberry-PI-and-PCF8574/
https://www.isopensource.com/blog/pcf8574-python-raspberry5.html


# Future Work
 - Identify pinout and other information to reuse the PDU 5V and 24V power supplies
 - Identify pinout and other information to reuse the current transformer (CT) section of the power board
 - Evaluate the possibility of using the embedded control system in other contexts.  This may be of limited value due to the ubiquity of Arduino, Raspberry Pi, ESP32and similar systems available; however the academic exercise could be valuable and any opportunity to re-use waste should be inherently valuable


