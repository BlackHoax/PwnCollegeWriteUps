import string

from pwn import process

# Launch the process
p = process('/challenge/run')
# create our alphabet
# We already know the format of the flag (pwn.college{...})
alphabet = string.ascii_letters + string.digits + '{.}'

# Encrypt our choosen plaintext the
# with same key used to encrypt
# the flag
def encPlain(plain):
    # Select the option to encrypt
    # our plaintext
    choice = 1
    p.recvuntil(b'Choice?')
    p.sendline(str(choice).encode())
    
    # send the plain text
    # to encrypt
    choice = plain
    p.recvuntil(b'Data?')
    p.sendline(choice.encode())

    # we select the ciphertext only
    charEnc = p.recvline().decode().split(': ')[1]
    return charEnc


# Encrypts the last n charaters
# of our flag
def encNLastFlagChars(n):
    # select the option to 
    # encrypt the n last characters
    # of our flag 
    choice = 2
    p.recvuntil(b'Choice?')
    p.sendline(str(choice).encode())

    # send the number of
    # characters to encrypt
    choice = nbrCharFlag
    p.recvuntil(b'Length?')
    p.sendline(str(choice).encode())

    # select only the encrypted part
    flagCharEnc = p.recvline().decode().split(': ')[1]
    return flagCharEnc


flagFound = False
flag = ''
nbrCharFlag = 1

while not flagFound:
    flagCharEnc = encNLastFlagChars(nbrCharFlag)

    charFound = False
    for c in alphabet:
        charEnc = encPlain(c + flag)
        if charEnc == flagCharEnc:
            flag = c + flag
            charFound = True
            break
        
    nbrCharFlag += 1

    if not charFound:
        print("[!] Impossible to retrieve one of the characters [!]")
        break

    if c == '{':
        flagFound = True
        flag = 'pwn.college' + flag
        print(flag)
        break


# stop the process
p.close() 
