from art import logo
print(logo)
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def caesar():
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))
    def encrypt(original_text, shift_amount):
        final_word = ""
        for char in original_text:
            if char in alphabet:
                x = alphabet.index(char)
                y = (x + shift_amount)%26
                final_word += alphabet[y]
            else:
                final_word += char
        print(final_word)

    def decrypt(original_text, shift_amount):
        final_word = ""
        for char in original_text:
            if char in alphabet:
                x = alphabet.index(char)
                y = (x - shift_amount)%26
                final_word += alphabet[y]
            else:
                final_word += char
        print(final_word)

    if direction == 'encode':
        encrypt(original_text=text, shift_amount=shift)
    elif direction == 'decode':
        decrypt(original_text=text, shift_amount=shift)

while True:
    caesar()
    ask = input("Type 'yes' if you want to go again. Otherwise, type 'no'.\n").lower()
    if ask == 'no':
        break