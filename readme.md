HTTP
Permite la comunicacion entre dispositivo y sistema (cliente y servidor).

Metodos:
GET (consultar informacion)
POST (Agregando valores a una base de datos)
PUT Y PATCH (Editar valores de una base de datos)
DELETE (Borrar registros, nunca borramos nada)


RESPONSE
Respuesta que devuelve el servidor: Statudes Code, Header y Body

Status Codes:
Level 200:
Que todo sale "ok"

Level 400:
Errores, falta de autorizacion, conflictos, no encontrado, Mala peticion.

Level 500:
Errores de servidor interno, Falla de conexion

Paths..

1. QUERY: Consulta con nombre entero


pip freeze > requirements.txt

pip install -r requirements.txt

deactivate

source venv/bin/activate
pip list 

gitignore = venv/__pycache__/ 

endpoint?clave=valor&otra_clave=valor

body recibe parametros para validar, 

Para INT: 
#gt para validar valor greater than 
#ge greater or equal 
#lt less than
#le less or equal 

Para STR:
min_length
max_length


curl es un comando para hacer peticiones HTTP desde la terminal 

clientes APIRest

Postman 
Bruno APIRest
Open Source

