# Datos de entrada 
anac = 0 
aact = 0 
# Datos de salida 
edad = 0 
# Leer datos de entrada 
anac =int(input("Dame el año actual:"))
aact =int(input("Dame el año de nacimiento:"))
# Proceso 
edad = aact - anac 

if edad>=18:
 print(f"Tu edad es:{edad} y eres mayor de edad.")
 # Datos de salida sin if 
 print(f"Tu edad es:{edad}.")