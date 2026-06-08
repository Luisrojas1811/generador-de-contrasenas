import random
import string

def generar_contrasena(longitud):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    contrasena = ''.join(random.choice(caracteres) for _ in range(longitud))
    return contrasena

def main():
    print("=== Generador de Contraseñas ===")
    
    while True:
        try:
            longitud = int(input("¿Cuántos caracteres querés? (mínimo 8): "))
            if longitud < 8:
                print("La contraseña debe tener al menos 8 caracteres.")
                continue
            break
        except ValueError:
            print("Ingresá un número válido.")
    
    contrasena = generar_contrasena(longitud)
    print(f"\nTu contraseña: {contrasena}")

if __name__ == "__main__":
    main()