
# PLATAFORMA DE MINIJUEGOS

import random


# LISTAS Y DATOS


usuarios = {}

# Usuario administrador por defecto
usuarios["admin"] = {
    "password": "1234",
    "tipo": "admin",
    "puntaje": 0
}


# FUNCIONES GENERALES

def registrar_jugador():
    print("""
    📝══════════════════════════════📝
           REGISTRO DE JUGADOR
    📝══════════════════════════════📝
    """)

    usuario = input("👤 Ingrese un nombre de usuario: ")

    if usuario in usuarios:
        print("⚠️ Ese usuario ya existe. Probá con otro nombre.")
        return

    password = input("🔑 Ingrese una contraseña: ")

    usuarios[usuario] = {
        "password": password,
        "tipo": "jugador",
        "puntaje": 0
    }

    print("🎉 ¡Jugador registrado correctamente! ¡Bienvenido/a! 🎊")


def iniciar_sesion():
    print("""
    🔐══════════════════════════════🔐
            INICIAR SESIÓN
    🔐══════════════════════════════🔐
    """)

    usuario = input("👤 Usuario: ")
    password = input("🔑 Contraseña: ")

    if usuario in usuarios and usuarios[usuario]["password"] == password:
        print("✅ ¡Inicio de sesión correcto! ¡A jugar! 🎮")
        return usuario
    else:
        print("❌ Datos incorrectos. Inténtalo nuevamente.")
        return None



# FUNCIONES ADMINISTRADOR

def menu_admin(admin):
    while True:
        print(f"""
    👑══════════════════════════════👑
         MENÚ ADMINISTRADOR
         Hola, {admin}!
    👑══════════════════════════════👑

    1️⃣ Ver usuarios 👥
    2️⃣ Eliminar usuario 🗑️
    3️⃣ Ver estadísticas 📊
    4️⃣ Cerrar sesión 🚪
        """)

        opcion = input("➡️ Seleccione una opción: ")

        if opcion == "1":
            ver_usuarios()

        elif opcion == "2":
            eliminar_usuario()

        elif opcion == "3":
            ver_estadisticas()

        elif opcion == "4":
            print("👋 Sesión cerrada. ¡Hasta pronto! 👑")
            break

        else:
            print("❌ Opción inválida. Elegí 1, 2, 3 o 4.")


def ver_usuarios():
    print("""
    👥══════════════════════════════👥
           LISTA DE USUARIOS
    👥══════════════════════════════👥
    """)

    for usuario, datos in usuarios.items():
        tipo_emoji = "👑" if datos["tipo"] == "admin" else "🎯"
        print(f"  {tipo_emoji} Usuario: {usuario}")
        print(f"     📋 Tipo: {datos['tipo']}")
        print(f"     🏆 Puntaje: {datos['puntaje']}")
        print("  ─────────────────────────────")


def eliminar_usuario():
    print("\n🗑️ ═══ ELIMINAR USUARIO ═══ 🗑️")
    usuario = input("👤 Ingrese el usuario a eliminar: ")

    if usuario == "admin":
        print("🚫 No se puede eliminar al administrador.")
        return

    if usuario in usuarios:
        del usuarios[usuario]
        print("✅ Usuario eliminado correctamente.")
    else:
        print("❌ Usuario no encontrado.")


def ver_estadisticas():
    print("""
    📊══════════════════════════════📊
              ESTADÍSTICAS
    📊══════════════════════════════📊
    """)

    cantidad = len(usuarios)
    print("👥 Usuarios registrados:", cantidad)

    mayor = 0
    mejor_jugador = ""

    for usuario, datos in usuarios.items():

        if datos["tipo"] == "jugador":

            if datos["puntaje"] > mayor:
                mayor = datos["puntaje"]
                mejor_jugador = usuario

    print("🥇 Mejor jugador:", mejor_jugador if mejor_jugador else "—")
    print("⭐ Mayor puntaje:", mayor)
    print("════════════════════════════════")


# FUNCIONES JUGADOR

def menu_jugador(usuario):
    while True:
        print(f"""
    🎯══════════════════════════════🎯
           MENÚ JUGADOR
           Hola, {usuario}!
    🎯══════════════════════════════🎯

    1️⃣ Jugar Piedra, Papel o Tijera ✊✋✌️
    2️⃣ Jugar Ahorcado 🪢
    3️⃣ Ver puntaje 🏆
    4️⃣ Cerrar sesión 🚪
        """)

        opcion = input("➡️ Seleccione una opción: ")

        if opcion == "1":
            jugar_piedra_papel_tijera(usuario)

        elif opcion == "3":
            print(f"🏆 Puntaje total de {usuario}: {usuarios[usuario]['puntaje']} ⭐")

        elif opcion == "4":
            print("👋 Sesión cerrada. ¡Nos vemos en la próxima! 🎮")
            break

        else:
            print("❌ Opción inválida. Elegí 1, 2, 3 o 4.")



# MINIJUEGO:
# PIEDRA PAPEL O TIJERA


def jugar_piedra_papel_tijera(usuario):

    opciones = ["piedra", "papel", "tijera"]

    print("""
    ✊══════════════════════════════✌️
       PIEDRA, PAPEL O TIJERA
    ✊══════════════════════════════✌️
    """)

    jugador = input("🎲 Elija piedra, papel o tijera: ").lower()

    if jugador not in opciones:
        print("❌ Opción inválida.")
        return

    computadora = random.choice(opciones)

    print(f"🤖 La computadora eligió: {computadora}")

    if jugador == computadora:
        print("🤝 ¡Empate! Intenten nuevamente.")

    elif (
        (jugador == "piedra" and computadora == "tijera") or
        (jugador == "papel" and computadora == "piedra") or
        (jugador == "tijera" and computadora == "papel")
    ):

        print("🎉 ¡Ganaste la ronda! +1 punto 🏆")
        usuarios[usuario]["puntaje"] += 1

    else:
        print("😢 Perdiste. ¡La próxima será!")


# MENÚ


while True:

    print("""
🎮══════════════════════════════🎮
      PLATAFORMA DE MINIJUEGOS
🎮══════════════════════════════🎮

1️⃣ Registrarse 📝
2️⃣ Iniciar sesión 🔐
3️⃣ Salir 🚪
""")

    opcion = input("➡️ Seleccione una opción: ")

    if opcion == "1":
        registrar_jugador()

    elif opcion == "2":

        usuario = iniciar_sesion()

        if usuario is not None:

            tipo = usuarios[usuario]["tipo"]

            if tipo == "admin":
                menu_admin(usuario)

            elif tipo == "jugador":
                menu_jugador(usuario)

    elif opcion == "3":
        print("👋 Programa finalizado. ¡Gracias por jugar! 🎮")
        break

    else:
        print("❌ Opción inválida. Elegí 1, 2 o 3.")
