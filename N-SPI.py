#!/usr/bin/env python3
import os
import sys

def banner():
    print("""
 /$$   /$$          /$$$$$$  /$$$$$$$  /$$$$$$
| $$$ | $$         /$$__  $$| $$__  $$|_  $$_/
| $$$$| $$        | $$  \__/| $$  \ $$  | $$  
| $$ $$ $$ /$$$$$$|  $$$$$$ | $$$$$$$/  | $$  
| $$  $$$$|______/ \____  $$| $$____/   | $$  
| $$\  $$$         /$$  \ $$| $$        | $$  
| $$ \  $$        |  $$$$$$/| $$       /$$$$$$
|__/  \__/         \______/ |__/      |______/
                                        
    """)

def menu():
    print("[1] Escaneo de red rapido (ping)")
    print("[2] Ver mi IP actual")
    print("[3] Salir")

    opcion = input("\nSelecciona una opcion: ")
    if opcion == "1":
        ip = input("Introduce la IP a escanear: ")
        os.system(f"ping -c 4 {ip}")
    elif opcion == "2":
        os.system("ifconfig")
    elif opcion == "3":
        print("Saliendo...")
        sys.exit()
    else:
        print("Opcion no valida.")
        menu()
if __name__ == "__main__":
    banner()
    menu()    
