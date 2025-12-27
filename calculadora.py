#--- DATA ENGINEER BOOTCAMP:Misión 1---
# Conceptos: Variables, Input y Casting

print("Inicializando Sistema de Notas...")

nombre_alumno = input("Nombre del alumno: ")

# INICIO SEGURO
try:
    #Intentamos convertir lo que escribe el usuario a numero
    nota_input = input("Ingrese la nota (0-20): ")
    nota_matematicas = float(nota_input)

# Validacion de negocio (Data Quality)
# Las notas no pueden ser negativos ni mayores a 20
    if 0 <= nota_matematicas <= 20:
    
    #Logica de aprobacion
        if nota_matematicas >= 11:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"
    
        print(f"Resultado para {nombre_alumno}: {nota_matematicas} ---> {estado}")
    else:
    #esto ocurre si pones 50 o -6
        print("Error de Datos: La nota debe estar entre 0 y 20.")
except ValueError:
    #Esto captura el error si escribe "diez" o "hola"
    print("Error Critico: Has ingresado texto en lugar de un numero. Por favor reinicia.") 