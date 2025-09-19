import json

class Reporte:
    def __init__(self):
        self.datos = []

    def obtener_datos(self):
        self.datos = [10, 20, 30, 40]

    def procesar_datos(self):
        return sum(self.datos) / len(self.datos)

    def generar_salida(self, promedio):
        return json.dumps({"promedio": promedio})

    def guardar_resultado(self, contenido):
        with open("reporte.json", "w") as f:
            f.write(contenido)

if __name__ == "__main__":
    reporte = Reporte()
    reporte.obtener_datos()
    promedio = reporte.procesar_datos()
    salida = reporte.generar_salida(promedio)
    reporte.guardar_resultado(salida)