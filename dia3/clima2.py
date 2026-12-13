import httpx
import json

params = {
    "latitude":-34.60, 
    "longitude":-58.23,
    "current":"temperature_2m",
    "hourly": "temperature_2m"
}

response = httpx.get("https://api.open-meteo.com/v1/forecast", params=params)

datos = response.json()

with open("datos_clima.json","w") as archivo:#al escribir con w
    json.dump(datos,archivo)

print("ya se creo el json")

with open("datos_clima.json","r") as archivo: #al leer con r
    dict_datos = json.load(archivo)#paso de json a dict

temps = dict_datos["hourly"]["temperature_2m"]
suma = 0

for i in range(len(temps)):
    suma += (temps[i])
    

prom = suma / len(temps)
maximo = max(temps)
minimo = min(temps)
print(prom)
print("El maximo es:",maximo)
print("El minimo es:",minimo)

