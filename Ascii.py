import pyfiglet

text = input("Enter the text to convert to ASCII art: ")
ascii_art = pyfiglet.figlet_format(text)
print(ascii_art) 
