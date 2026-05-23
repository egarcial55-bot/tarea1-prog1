import psycopg2
from psycopg2 import OperationalError

# ----------------------
# CONFIGURACIÓN (PON TU CONTRASEÑA DE POSTGRES AQUÍ)
# ----------------------
DB_HOST = "localhost"
DB_PORT = "5432"
DB_USER = "postgres"
DB_PASS = "38006"
DB_NAME = "tarea1"

# ==============================================
# FUNCIONES DE CONEXIÓN Y CREACIÓN DE ESTRUCTURA
# ==============================================

def crear_base_datos():
    try:
        conexion = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASS,
            database="postgres"
        )
        conexion.autocommit = True
        cursor = conexion.cursor()
        cursor.execute(f"SELECT 1 FROM pg_database WHERE datname = '{DB_NAME}'")
        existe = cursor.fetchone()
        if not existe:
            cursor.execute(f"CREATE DATABASE {DB_NAME}")
            print("✅ Base de datos 'tarea1' creada exitosamente.")
        else:
            print("ℹ️ La base de datos ya existe.")
        cursor.close()
        conexion.close()
    except OperationalError as e:
        print(f"❌ Error: {e}")


def conectar():
    try:
        return psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASS,
            database=DB_NAME
        )
    except OperationalError as e:
        print(f"❌ Error de conexión: {e}")
        return None


def crear_tabla_alumno():
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
        tabla_sql = """
        CREATE TABLE IF NOT EXISTS alumno (
            id SERIAL PRIMARY KEY,
            carnet VARCHAR(15) UNIQUE NOT NULL,
            nombre VARCHAR(100) NOT NULL,
            apellido VARCHAR(100) NOT NULL,
            carrera VARCHAR(150),
            email VARCHAR(150),
            telefono VARCHAR(20),
            fecha_registro DATE DEFAULT CURRENT_DATE
        );
        """
        cursor.execute(tabla_sql)
        conexion.commit()
        cursor.close()
        conexion.close()
        print("✅ Tabla 'alumno' verificada.")


# ==============================================
# 👉 OPERACIONES CRUD (LO QUE PIDE LA TAREA)
# ==============================================

def agregar_alumno():
    print("\n--- 📝 AGREGAR NUEVO ALUMNO ---")
    carnet = input("Carnet: ").strip()
    nombre = input("Nombre: ").strip()
    apellido = input("Apellido: ").strip()
    carrera = input("Carrera: ").strip()
    email = input("Email: ").strip()
    telefono = input("Teléfono: ").strip()

    conexion = conectar()
    if conexion:
        try:
            cursor = conexion.cursor()
            query = "INSERT INTO alumno (carnet, nombre, apellido, carrera, email, telefono) VALUES (%s, %s, %s, %s, %s, %s)"
            cursor.execute(query, (carnet, nombre, apellido, carrera, email, telefono))
            conexion.commit()
            print("✅ Alumno agregado correctamente.")
        except psycopg2.IntegrityError:
            print("❌ ERROR: El carnet ya existe.")
        finally:
            conexion.close()


def listar_alumnos():
    print("\n--- 📋 LISTA DE ALUMNOS ---")
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM alumno ORDER BY fecha_registro DESC")
        alumnos = cursor.fetchall()
        if not alumnos:
            print("ℹ️ No hay alumnos registrados.")
        else:
            for alu in alumnos:
                print(f"ID: {alu[0]} | Carnet: {alu[1]} | {alu[2]} {alu[3]} | Carrera: {alu[4]} | Fecha: {alu[7]}")
        conexion.close()


def modificar_alumno():
    print("\n--- ✏️ MODIFICAR ALUMNO ---")
    carnet_buscar = input("Ingrese el carnet del alumno: ").strip()
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM alumno WHERE carnet = %s", (carnet_buscar,))
        alumno = cursor.fetchone()
        if not alumno:
            print("❌ Alumno no encontrado.")
            conexion.close()
            return

        nuevo_nombre = input(f"Nombre [{alumno[2]}]: ").strip() or alumno[2]
        nuevo_apellido = input(f"Apellido [{alumno[3]}]: ").strip() or alumno[3]
        nueva_carrera = input(f"Carrera [{alumno[4]}]: ").strip() or alumno[4]
        nuevo_email = input(f"Email [{alumno[5]}]: ").strip() or alumno[5]
        nuevo_telefono = input(f"Teléfono [{alumno[6]}]: ").strip() or alumno[6]

        query = "UPDATE alumno SET nombre=%s, apellido=%s, carrera=%s, email=%s, telefono=%s WHERE carnet=%s"
        cursor.execute(query, (nuevo_nombre, nuevo_apellido, nueva_carrera, nuevo_email, nuevo_telefono, carnet_buscar))
        conexion.commit()
        print("✅ Alumno modificado.")
        conexion.close()


def eliminar_alumno():
    print("\n--- 🗑️ ELIMINAR ALUMNO ---")
    carnet_buscar = input("Ingrese el carnet del alumno: ").strip()
    conexion = conectar()
    if conexion:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM alumno WHERE carnet = %s", (carnet_buscar,))
        if cursor.rowcount > 0:
            conexion.commit()
            print("✅ Alumno eliminado.")
        else:
            print("❌ Alumno no encontrado.")
        conexion.close()


# ==============================================
# 📋 MENÚ PRINCIPAL
# ==============================================

def menu():
    while True:
        print("\n" + "="*40)
        print("📚 TAREA 1 - CRUD PYTHON + POSTGRESQL")
        print("="*40)
        print("1. Agregar alumno")
        print("2. Modificar datos de un alumno")
        print("3. Listar todos los alumnos")
        print("4. Eliminar alumno")
        print("5. Salir")
        print("="*40)
        opcion = input("Seleccione una opción: ")

        if opcion == "1": agregar_alumno()
        elif opcion == "2": modificar_alumno()
        elif opcion == "3": listar_alumnos()
        elif opcion == "4": eliminar_alumno()
        elif opcion == "5":
            print("👋 Saliendo del sistema...")
            break
        else: print("⚠️ Opción inválida.")


# ==============================================
# 🚀 EJECUCIÓN PRINCIPAL
# ==============================================
if __name__ == "__main__":
    crear_base_datos()
    crear_tabla_alumno()
    menu()