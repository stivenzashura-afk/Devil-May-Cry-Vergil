import random  # Invocamos el superpoder de los números al azar

# Creamos las barras de vida (Nuestras variables)
vida_vergil = 100
vida_boss = 150

print("=== DEVIL MAY CRY: CONSOLE EDITION ===")
print("¡Te enfrentas a un Demonio Mayor! Prepárate.")
# El bucle se repetirá MIENTRAS ambos tengan más de 0 de vida
while vida_vergil > 0 and vida_boss > 0:
    
    print(f"\n--- Tu Vida: {vida_vergil} | Vida del Boss: {vida_boss} ---")
    
    # Preguntamos al jugador qué quiere hacer
    print("¿Qué deseas hacer?")
    print("1. Atacar con la Yamato")
    print("2. Esquivar con Trick Down")
    print("3. ¡JUDGEMENT CUT END! (Cuesta 15 de vida)")
    
    opcion = input("Elige tu opción (1 , 2 o 3): ")
    if opcion == "1":
    # La computadora revisa: "¿El jugador escribió 1?"
    # Si la respuesta es SÍ, ejecuta lo que esté aquí adentro.
      print("¡Cortas al enemigo con la Yamato!")

    elif opcion == "2":
    # Si el jugador NO escribió 1, la computadora pasa al Plan B:
    # "¿El jugador escribió 2?" 
    # Si la respuesta es SÍ, ejecuta esto:
        print("Te mueves rápido con Trick Down.")
    elif opcion == "3":
        costo_vida = 15
        vida_vergil = vida_vergil - costo_vida # Te quitas vida a ti mismo
        # El daño del JCE va a ser masivo (entre 45 y 70)
        daño_jce = random.randint(45, 70)
        vida_boss = vida_boss - daño_jce
        
        print(f"¡Desenvainas la Yamato a la velocidad de la luz!")
        print(f"-> Sacrificas {costo_vida} de vida, pero desatas el JUDGEMENT CUT END.")
        print(f"-> ¡Le revientas {daño_jce} de daño al Boss!")

    else:
        print("Opción inválida. Te quedaste quieto y el boss te golpea.")
    
    # === AQUÍ ENTRA TU LÓGICA ===
    if opcion == "1":
        # Calculamos un daño al azar entre 15 y 30
        daño_jugador = random.randint(15, 30)
        vida_boss = vida_boss - daño_jugador
        print(f"¡Cortas al enemigo con la Yamato! Le hiciste {daño_jugador} de daño.")

    elif opcion == "2":
        print("¡Te mueves rápido con Trick Down y esquivas el contraataque!")
        # Ponemos una variable para recordar que esquivamos con éxito
        esquivó = True

    # Si el jugador NO eligió la opción 2, el boss ataca
    if opcion != "2":
        daño_boss = random.randint(10, 25)
        vida_vergil = vida_vergil - daño_boss
        print(f"El Boss ruge y te golpea, causándote {daño_boss} de daño.")
        # El juego sale del bucle cuando alguien muere. Evaluamos el ganador:
print("\n=== FIN DE LA BATALLA ===")
if vida_vergil > 0:
    print("¡SMOKIN' SEXY STYLE! Has derrotado al demonio. Vergil gana.")
else:
    print("Has caído en batalla... Te falta motivación.")