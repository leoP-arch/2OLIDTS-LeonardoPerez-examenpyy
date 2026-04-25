from collections import deque

def recorrer_cola(cola):
    if not cola:
        print("La cola esta vacia.")
        return
   
    print(" -> ".join(map(str, cola)))

def eliminar_elementos(cola):
    posicion = 1
    while len(cola) > 0:
        valor = cola.popleft() 
        print(f"Posicion: {posicion} | Valor a borrar: {valor} | Mensaje: Elemento eliminado.")
        posicion += 1

def main():
 
    cola1 = deque()
    cola2 = deque()


    datos_float = [10.5, 20.3, 30.8, 40.2, 50.9, 60.1, 70.4, 80.7, 90.0, 100.11]
    cola1.extend(datos_float)

    print("Ingrese 10 nombres de animales para la Cola 2:")
    for i in range(10):
        animal = input(f"Animal {i+1}: ")
        cola2.append(animal)

    print("\n--- Recorrido Cola 1 (Floats) ---")
    recorrer_cola(cola1)
    
    print("\n--- Recorrido Cola 2 (Animales) ---")
    recorrer_cola(cola2)

    print("\n--- Procesando Eliminacion Cola 1 ---")
    eliminar_elementos(cola1)

    print("\n--- Procesando Eliminacion Cola 2 ---")
    eliminar_elementos(cola2)

if __name__ == "__main__":
    main()

