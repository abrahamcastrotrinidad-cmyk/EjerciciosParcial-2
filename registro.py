from supabase import create_client, Client
# 1. Credenciales de conexión (Sustituir con las de tu proyecto)
URL = "https://thymruwiahsnomccwwhz.supabase.co"
KEY = "sb_publishable__jm3-S8qz-VeksRriPzFog_W0Co3TJo"
supabase: Client = create_client(URL, KEY)
print("=== SISTEMA DE REGISTRO DE USUARIOS ===")
correo = input("Ingresa tu correo electrónico: ")
contrasena = input("Crea una contraseña (mínimo 6 caracteres): ")
# 2. Registro y envío automático de correo de verificación
try:
    respuesta = supabase.auth.sign_up({
    "email": correo,
    "password": contrasena
    })
    print("\n¡Registro exitoso!")
    print("Se ha enviado un correo de verificación a:", correo)
    print("Revisa tu bandeja de entrada o carpeta de spam.")
except Exception as error:
    print("\nOcurrió un error al registrar:", error)

