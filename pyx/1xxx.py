from colorama import Fore, Back, Style, init

init(autoreset=True)

print(Fore.RED + "RED")
print(Fore.GREEN + "GREEN")
print(Fore.BLUE + "BLUE")
print(Fore.YELLOW + "YELLOW")
print(Fore.CYAN + "CYAN")
print(Fore.MAGENTA + "MAGENTA")

print(Back.RED + " RED BACKGROUND ")
print(Back.BLUE + " BLUE BACKGROUND ")

print(Style.BRIGHT + "BRIGHT TEXT")
print(Style.DIM + "DIM TEXT")