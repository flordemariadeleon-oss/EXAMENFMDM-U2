import mysql.connector

conexion = mysql.connector.connect(
host  = "localhost",
user = "root",
password = "123456789",
database = "Restaurante"
)
cursor = conexion.cursor()

catalogo = []

print("        🍳Bienvenido al Menu del Restaurante🍳    ")
while True:
    print("-----------------------------------------------------------------")
    print("1. Agregar Platillo")
    print("2. Eliminar Platillo")
    print("3. Mostrar Platillo")
    print("4. Salir del Programa")

    opcion = input("Ingrese la opcion que desea realizar: ")

    if opcion == "1":
        plato = input("Ingrese el nombre del platillo a ingresar: ").strip()
        if plato:
            sql = "INSERT INTO Plato (Nombre) VALUES (%s)"
            valores = (plato,)
            cursor.execute(sql, valores)
            conexion.commit()
            print(f" El plato {plato}, fue agregado al menu")
            print()
        else:
            print("No se puede agregar un plato vacio")
            print()

    elif opcion == "2":
        plato = input("Ingrese el nombre del platillo a eliminar").strip()
        sql = "DELETE FROM Plato WHERE nombre = %s"
        valores = (plato,)
        cursor.execute(sql, valores)
        conexion.commit()
        if cursor.rowcount >0:
            print(f" Plato {plato} eliminado del Menu ")
            print()
        else:
            print(f"El Plato {plato} no se encuentra en el menu")
            print()

    elif opcion == "3":
        cursor.execute("SELECT idPlato, nombre FROM Plato ")
        plato = cursor.fetchall()
        if len(plato) == 0:
            print("El Menu esta vacio, no se encontro ninguno registrado")
            print()
        else:
            print("     Menu del Restaurante     ")
            print("--------------------------------------")
            for plato in plato:
                print(f"{plato[0]},{plato[1]}")
    elif opcion == "4":
        print("Gracias por visitarnos. Hata luegooo")
        break
    else:
        print("Ha ingresado una opcion invalida. Ingrese una de las opciones dadas")
        print()

cursor.close()
conexion.close()








