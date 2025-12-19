from pwn import *
import string

index = 0
length = 1
choice = 2

flag = ""
flag_found = False

alphabet = string.ascii_letters + string.digits + string.punctuation
enc_alph_map = {} 

# on lance le challenge
p = process('/challenge/run')

# on chiffre chaque lettre
# par la clée pour ne pas
# répeter ce processus à chaque fois
# puis on stocke dans un dictionnaire
for c in alphabet:
    choice = 1
    p.recvuntil(b'Choice')
    p.sendline(str(choice).encode()) 
    
    p.recvuntil(b'Data')
    # on envoie le caractère à chiffrer
    p.sendline(c.encode())
    
    out = p.recvline()
    # on recupère le chiffré
    char_enc = out.decode().split(': ')[1].strip()
    # on enregistre la paire clair:chiffré correspondant 
    enc_alph_map[c] = char_enc


while not flag_found:
    # nous allons comparer le chiffré
    # de chaque caractère du flag aux
    # valeurs de notre dictionnaire pour retrouver
    # le caractère correspondant
    choice = 2
    p.recvuntil(b'Choice')
    p.sendline(str(choice).encode())

    p.recvuntil(b'Index')
    p.sendline(str(index).encode())

    p.recvuntil(b'Length')
    p.sendline(str(length).encode())

    out = p.recvline().decode()
    # on recupère le chiffé du caractère 
    # à la position [index] du flag
    flag_char_enc = out.strip().split(" ")[2]

    char_found = False

    # on cherche le caractère correspondant
    for char_clear, char_enc in enc_alph_map.items():
        if flag_char_enc == char_enc:
            char_found = True
            flag += char_clear
            print(f"[+] Flag: {flag}")
            break

    index += 1
    
    # Si on ne trouve pas à caractères
    # C'est que notre alphabet est
    # trop petit, on quitte
    if char_found == False:
        print(f"[!] Impossible to retrive char n°{index+1}")
        exit()

    # Si on retrouve le caractère '}'
    # C'est qu'on a eu tout le flag
    if flag[-1] == '}':
        flag_found = True


print('-'*10 + '-'*len(flag))
print(f"[+] Flag: {flag}")
print('-'*10 + '-'*len(flag))

p.close()