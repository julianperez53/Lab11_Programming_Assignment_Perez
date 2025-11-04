"""Print degrees of rotation between 0 and 360 given user input int
Degrees of Rotation
Author: Julian Perez
Date: 11/03/2025
"""

def rotation_degrees(num):
    """
    Returns degrees rotated between 0 and 360 based on int inputted

    Args:
    num: int that will be used to calculate degrees of rotation

    Raises:
    TypeError if type(num) is not a string

    Returns:
    Int between 0 and 360 based on input
    """
    try:
        if type(num) == str:
            raise TypeError('You can\'t use strings')
        if type(num) == float:
            raise TypeError('Input a whole number integer instead')
    except TypeError as e:
        return None
    else:
        if num >= 0 and num <= 360:
            return num
        elif num > 360:
            while num > 360:
                num = num - 360
            return num
        elif num < 0:
            while num < 0:
                num = num + 360
            return num
        
def main():
    """
    Utilize function rotation_degrees with user input then print result

    Raises:
    ValueError if degree_input cannot be converted to int
    """
    degree_input = input('Input degrees of rotation: ')
    try:
        degrees = rotation_degrees(int(degree_input))
        print(f'Degrees of rotation: {degrees}')
    except ValueError as e:
        print(f'Input was not a valid integer')

main()