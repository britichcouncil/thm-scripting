#!/usr/bin/env python3
"""
Step 1: Connect to the UDP server on port 4000,
send b"hello", and print the server's first response.
"""

import socket
import sys
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.exceptions import InvalidTag
import hashlib

# ---- CONFIG ----
HOST = "10.81.174.104"  # target IP as CLI arg
PORT = 4000
TIMEOUT = 5  # seconds
key = b"thisisaverysecretkeyl337"
iv = b"secureivl337"

def decrypt_gcm(key, iv, ct, tag):
    d = Cipher(algorithms.AES(key), modes.GCM(iv, tag)).decryptor()
    return d.update(ct) + d.finalize()


def main():
    # 1. Create UDP socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
    #Sending Hello
        payload1 = b"hello"
        print(f"sending payload {payload1}")
        sock.sendto(payload1, (HOST, PORT))
        data, addr = sock.recvfrom(4096)
        print(f"[+] Received {len(data)} bytes from {addr}")
        print("[+] Raw bytes:")
        print(repr(data))

    #Sending Ready
        payload2 = b"ready"
        print(f"sending payload {payload2}")
        sock.sendto(payload2, (HOST, PORT))
        data, addr = sock.recvfrom(4096)
        print(f"[+] Received {len(data)} bytes from {addr}")
        print("[+] Raw bytes:")
        print(repr(data))
    #Flag retrieval
        fPayload = b"final"
        checksum = b"]w\xf0\x18\xd2\xbfwx`T\x86U\xd8Ms\x82\xdc'\xd6\xce\x81n\xdeh\xf6]rb\x14c\xd9\xda"    
        while True:
            sock.sendto(fPayload, (HOST, PORT))
            flag= sock.recv(4096)
            tag=sock.recv(4096)
            tag = bytes(tag)
            flag_text = decrypt_gcm(key, iv, flag, tag)
            flag_checksum = hashlib.sha256(flag_text).digest()
            if checksum == flag_checksum:
                print(f"Here's the flag {flag_text.decode()}")
                break
            

    except Exception as e:
        print(f"[-] Error: {e}")
    finally:
        sock.close()


if __name__ == "__main__":
    main()