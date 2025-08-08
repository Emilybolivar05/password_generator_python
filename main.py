import string
import random

print("🔐 Secure Password Generator 🔐")

# 1. Ask for password length
length = int(input("How many characters should your password have?: "))

# 2. Ask for character types
use_uppercase = input("Do you want to include uppercase letters? (y/n): ").lower() == 'y'
use_lowercase = input("Do you want to include lowercase letters? (y/n): ").lower() == 'y'
use_numbers = input("Do you want to include numbers? (y/n): ").lower() == 'y'
use_symbols = input("Do you want to include symbols? (y/n): ").lower() == 'y'

# 3. Validate that at least one character type was selected
if not (use_uppercase or use_lowercase or use_numbers or use_symbols):
    print("❌ You must select at least one character type to generate the password.")
    exit()

# 4. Create the pool of possible characters
characters = ""

if use_uppercase:
    characters += string.ascii_uppercase  

if use_lowercase:
    characters += string.ascii_lowercase  

if use_numbers:
    characters += string.digits  

if use_symbols:
    characters += string.punctuation  