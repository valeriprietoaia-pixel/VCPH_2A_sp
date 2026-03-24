# edad = aact-anac
# Declarar variables 
aact = 0 
anac = 0 
# Datos de salida
edad = 0 
# Solicitar los datos 
aact = int(input("Dame el año actual:"))
anac = int(input("Dame el año de nacimiento:"))
# Calcular la edad 
edad = aact-anac
# Mostrar los resultados 
print(f"Si naciste en el año {anac} en el año {aact} tendras {edad} años")