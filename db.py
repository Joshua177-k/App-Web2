import sqlite3

db_name = "academy.db"


def create_db():

    conn = sqlite3.connect(db_name)

    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inscripciones(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            nombre TEXT,

            edad INTEGER,

            acudiente TEXT,

            telefono TEXT,

            categoria TEXT,

            horario TEXT

        )
    ''')

    conn.commit()

    conn.close()


def guardar_inscripcion(nombre,
                         edad,
                         acudiente,
                         telefono,
                         categoria,
                         horario):

    conn = sqlite3.connect(db_name)

    cursor = conn.cursor()

    cursor.execute("""

        INSERT INTO inscripciones
        (nombre,edad,acudiente,telefono,categoria,horario)

        VALUES(?,?,?,?,?,?)

    """,(nombre,
         edad,
         acudiente,
         telefono,
         categoria,
         horario))

    conn.commit()

    conn.close()



def ver_inscripciones():

    conn = sqlite3.connect(db_name)

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM inscripciones")

    registros = cursor.fetchall()

    conn.close()

    return registros


def cupos_disponibles(categoria):

    conn = sqlite3.connect(db_name)

    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM inscripciones WHERE categoria = ?",
        (categoria,)
    )

    inscritos = cursor.fetchone()[0]

    conn.close()

    return 100 - inscritos

def hay_cupos(categoria):

    return cupos_disponibles(categoria) > 0

def total_inscritos():

    conn = sqlite3.connect(db_name)

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM inscripciones")

    total = cursor.fetchone()[0]

    conn.close()

    return total


if __name__ == "__main__":

    create_db()

    print("\n🏆 ELITE FOOTBALL ACADEMY 🏆")
    print("=" * 50)
    print("BASE DE DATOS CREADA CORRECTAMENTE")
    print("=" * 50)

    registros = ver_inscripciones()

    if len(registros) == 0:

        print("\n⚠️ No hay inscripciones registradas.\n")

    else:

        print("\n📋 INSCRIPCIONES REGISTRADAS\n")

        for registro in registros:

            print("=" * 50)
            print(f"🆔 Inscripción #{registro[0]}")
            print("=" * 50)

            print(f"👦 Jugador     : {registro[1]}")
            print(f"🎂 Edad        : {registro[2]} años")
            print(f"👤 Acudiente   : {registro[3]}")
            print(f"📞 Teléfono    : {registro[4]}")
            print(f"⚽ Categoría   : {registro[5]}")
            print(f"🕒 Horario     : {registro[6]}")

            print("=" * 50)
            print()
