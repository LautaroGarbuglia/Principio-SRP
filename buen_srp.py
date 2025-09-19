import json

class FuenteDatos:
    def obtener_datos(self):
        return [10, 20, 30, 40]

class ProcesadorPromedio:
    def procesar(self, datos):
        return sum(datos) / len(datos)

class GeneradorJSON:
    def generar(self, resultado):
        return json.dumps({"promedio": resultado})

class GuardarArchivo:
    def entregar(self, contenido, nombre="reporte.json"):
        with open(nombre, "w") as f:
            f.write(contenido)
        print(f"Reporte guardado en {nombre}")

class Reporte:
    def __init__(self, fuente, procesador, generador, entregador):
        self.fuente = fuente
        self.procesador = procesador
        self.generador = generador
        self.entregador = entregador

    def ejecutar(self):
        datos = self.fuente.obtener_datos()
        resultado = self.procesador.procesar(datos)
        salida = self.generador.generar(resultado)
        self.entregador.entregar(salida)

if __name__ == "__main__":
    fuente = FuenteDatos()
    procesador = ProcesadorPromedio()
    generador = GeneradorJSON()
    entregador = GuardarArchivo()

    reporte = Reporte(fuente, procesador, generador, entregador)
    reporte.ejecutar()