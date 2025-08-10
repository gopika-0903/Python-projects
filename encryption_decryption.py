import random
import string
chars = list(string.ascii_letters+string.digits+string.punctuation+" ")
key=chars.copy()
random.shuffle(key)
print("ENCRYPTION")
plain_text= input("enter the plain text: ")
cipher_text=""
for i in plain_text:
    ind=chars.index(i)
    cipher_text+=key[ind]
print(f"The plain text is : {plain_text}")
print(f"The encrypted text is :{cipher_text}")

print("DECRYPTION")
encrypted_text= input("enter the cipher text: ")
decrypted_text=""
for i in encrypted_text:
    ind=key.index(i)
    decrypted_text+=chars[ind]
print(f"The plain text is : {encrypted_text}")
print(f"The encrypted text is :{decrypted_text}")