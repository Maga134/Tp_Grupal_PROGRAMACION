# USUARIOS

usuarios = {}

# Usuario administrador por defecto
usuarios["admin"] = {
    "password": "1234",
    "tipo": "admin",
    "puntaje": 0
}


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
