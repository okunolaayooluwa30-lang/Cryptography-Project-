from cryptography.fernet import Fernet

# generate key
key = Fernet.generate_key()

# create object
f = Fernet(key)

# save key
with open('key.key', 'wb')as filekey:
    filekey.write(key)

#read key
with open('key.key', 'rb')as filekey:
    key = filekey.read()
    
#read the file
with open('AI.jpg', 'rb')as file:
    original_file = file.read()

#encrypt
encrypted = f.encrypt(original_file)

# save encrypted file
with open('enc_AI.jpg', 'wb')as file:
    file.write(encrypted)

# decrypt the audio
f = Fernet(key)
with open('enc_AI.jpg', 'rb')as file:
    encrypted_file = file.read()
decrypted = f.decrypt(encrypted_file)

with open('decrypted_aisciences.wav', 'wb')as file:
    file.write(decrypted)
    
    
    

    