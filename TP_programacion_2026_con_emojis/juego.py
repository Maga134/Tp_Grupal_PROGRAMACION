import random

usuario_registrado = ""
contrasena_registrada = ""
puntaje = 0

while True:

    print("""
🎮══════════════════════════════🎮
          MENÚ PRINCIPAL
🎮══════════════════════════════🎮

1️⃣ Registrarse 📝
2️⃣ Iniciar sesión 🔐
3️⃣ Salir 🚪
""")
    opcion = input("➡️ Seleccione una opción: ")

    if opcion == "1":

        print("\n📝 ═══ REGISTRO ═══ 📝")
        usuario_registrado = input("👤 Ingrese un nombre: ")
        contrasena_registrada = input("🔑 Ingrese una contraseña: ")

        print("🎉 ¡Jugador registrado correctamente! ¡Bienvenido/a! 😄")

    elif opcion == "2":

        print("\n🔐 ═══ INICIAR SESIÓN ═══ 🔐")
        usuario = input("👤 Usuario: ")
        contrasena = input("🔑 Contraseña: ")

        if usuario == usuario_registrado and contrasena == contrasena_registrada:

            print("✅ ¡Inicio de sesión correcto! ¡A divertirse! 🎮")

            while True:

                print("""
    🎮══════════════════════════════🎮
              🪢 AHORCADO 🪢
    🎮══════════════════════════════🎮

    1️⃣ Jugar 🕹️
    2️⃣ Ver puntaje 🏆
    3️⃣ Cerrar sesión 🚪

    ════════════════════════════════
    """)

                opcion_juego = input("➡️ Seleccione una opción: ")

                if opcion_juego == "1":

                    palabras = ["python", "juego", "codigo"]
                    palabra = random.choice(palabras)

                    intentos = 6
                    adivinada = ""

                    while intentos > 0:
                        print("\n🎮 ══════ AHORCADO ══════ 🎮")
                        print("💡 ¡Tenés 6 intentos para descubrir la palabra!")

                        print("\n📝 Palabra:", adivinada if adivinada else "_ _ _")
                        print("❤️ Intentos restantes:", intentos)

                        letra = input("🔤 Ingrese una letra: ")

                        if letra in palabra:

                            adivinada = adivinada + letra
                            print("✅ ¡Letra correcta!")

                            if len(adivinada) >= len(palabra):

                                print("🎉 ¡Ganaste la ronda! +1 punto 🏆")
                                puntaje += 1
                                break

                        else:

                            intentos -= 1
                            print("❌ Letra incorrecta")

                    if intentos == 0:
                        print("💀 Perdiste...")
                        print(f"📖 La palabra era: {palabra}")

                elif opcion_juego == "2":

                    print(f"🏆 Tu puntaje: {puntaje} ⭐")

                elif opcion_juego == "3":

                    print("👋 Sesión cerrada. ¡Hasta la próxima! 🎮")
                    break

                else:

                    print("❌ Opción incorrecta")

        else:

            print("❌ Usuario o contraseña incorrectos. Inténtalo nuevamente.")

    elif opcion == "3":

        print("👋 Programa finalizado. ¡Gracias por jugar! 🎮")
        break

    else:

        print("❌ Opción incorrecta")
