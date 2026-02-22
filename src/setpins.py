import time

from pcf8574 import PCF8574

ADDR=0x20 # found with i2cdetect -y 1

mypcf = PCF8574(1, ADDR)


def setpins(pcf, state, pins=None):
    """
    Set remote output pins to the specified state.   Can be used in multiple ways:
    - Provide a single state value (True/False), no pins.  Will write all 8 pins to the specified state
    - Provide a list of desired pin state values, must be 8 values; provide no pin number; will write all 8 pins to the corresponding state in the list
    - Provide a single state value and one or more pin values; the given state will be written to the pins requested
    - Provide a list of desired pin state values and a list of pins to write.  The requested pins will be set to their corresponding state.  The list must contain at least as many values necessary for the highest pin index requested.

    Args:
        state: Boolean or list of booleans to map the output pins to
        pins: 0-7 integer or list of integers of pin indices to write. If not provided

    Returns:
        None

    """

    # If no pin indices are requested, all 8 pins will be written, synthesize a list 0..7
    if pins is None:
        pins = list(range(0,8))

    # if pins was provided but it is not a list, generate a list containing the one value given.  Assumes this is an integer, other types unexpected
    if not isinstance(pins,list):
        pins = [pins]

    # if a list of states was given, pass that through
    if isinstance(state,list):
        states = state
    # otherwise take the single state value given and create a list of 8 values
    else:
        states = [state]*8


    # all of that means that this loop will perform the intended action based on the possible usages in the docstring above.
    for pin in pins:
        pcf.set_output(pin,states[pin])
