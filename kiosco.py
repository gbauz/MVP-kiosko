def registrar_visitante():
 rostro = capturar_rostro()
 documento = escanear_documento()
 datos = extraer_datos(documento)
 return datos
def capturar_rostro():
 return "imagen_rostro.jpg"
def escanear_documento():
 return "imagen_documento.jpg"
def extraer_datos(doc):
 return {"nombre": "Juan Pérez", "cedula": "1234567890"}
