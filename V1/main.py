import csv
import os
import sys
from PySide6.QtWidgets import QApplication, QFileDialog, QMainWindow
from FrontEndPrograma import Ui_MainWindow  
   
class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ruta_csv = None  # Para guardar la ruta del archivo cargado

        # Conectar las acciones del menú Archivo
        self.ui.actionAbrir_CSV.triggered.connect(self.abrir_csv)
        self.ui.actionCerrar.triggered.connect(self.close)

    def abrir_csv(self):
        ruta, _ = QFileDialog.getOpenFileName(
            self,
            "Abrir archivo CSV",
            "",
            "Archivos CSV (*.csv);;Todos los archivos (*)"
        )
        if not ruta:
            return
        self.ruta_csv = ruta
        nombre_archivo = os.path.basename(ruta)
        self.ui.statusbar.showMessage(f"Archivo cargado: {nombre_archivo}")

        # Leer el contenido del CSV
        with open(ruta, mode="r", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo) 
            filas = list(lector)
            print(f"Se leyeron {len(filas)} filas de {nombre_archivo}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())
