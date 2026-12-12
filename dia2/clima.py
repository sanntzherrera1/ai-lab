#httpx la libreria para hacer peticiones web

import httpx
import json

params={
    "latitude":-34.60, 
    "longitude":-58.23,
    "current":"temperature_2m"
}
    
#ejemplo de consulta a api
response = httpx.get("https://api.open-meteo.com/v1/forecast", params=params)

datos = response.json() #pasarlo a json dentro de datos


with open("datos_clima.json","w") as archivo:#mientras este abierto 
    json.dump(datos,archivo)


