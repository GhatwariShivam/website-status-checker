from os import name, system

def clear_screen():
    """It clear the screen."""
    
    if name == "nt":
        system("cls")
    elif name == "posix":
        system("clear")