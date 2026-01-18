from PyPDF2 import PdfReader 
import re
import pandas as pd
rutaArch = 'C:/Users/Usuario/Documents/URL/5th Semester/Compiladores/Analisis Anual 2018 ETAS.pdf'
print(rutaArch)
documento = PdfReader(rutaArch)
pagina = documento.pages[4]
texto = pagina.extract_text()
patron = r'(\d+)\s+(\d+)\s+(.+?)\s\s(.+?)\s\s(.+?)\s+(\d+)'
datos = re.findall(patron, texto)
print('DATOS DE LA TABLA:')
print(f'\n',datos)



etas = pd.DataFrame(datos, columns=['No.', 'SE',
                                    'Área de Salud', 'ETA reportada',
                                        'Fuente de Contagio', 'No. de Casos'])
print('\nDataFrame de ETAS:')
print(etas)

etas.to_csv('C:/Users/Usuario/Documents/URL/5th Semester/Compiladores/ETAS_2018.csv', index=False)
print('\nArchivo CSV creado exitosamente.')