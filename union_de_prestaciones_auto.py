
import streamlit as st
import os

# Encabezado con | al inicio y al final, y 32 columnas
ENCABEZADO = "H.CLINICA|APELLIDO Y NOMBRE|PERIODO|COD.OBRA|COBERTURA|PLAN|NRO.FACTURA|FECHA REND|IMPORTE REND.HC|ALIC.IVA|QUIEN FAC.|TIP.NOM|COD.NOM|PRESTACION|CANTID.|FECHA PRES|HORA|PANTALLA|IMPORTE UNIT.|IMPORTE PREST.|ORIGEN|AFILIADO|ADMIS|HC UNICA|TIPO DE MARCA|PROTOCOLO 1|PROTOCOLO 2|PROTOCOLO 3|PROTOCOLO 4|PROTOCOLO 5|COD.MA|"
NUM_COLUMNAS = len(ENCABEZADO.split("|")) - 2  # Restamos los dos pipes extra

st.title("Unificador de archivos TXT con ajuste de columnas")
carpeta_origen = st.text_input("Ingresá la ruta de la carpeta con los archivos TXT")

if carpeta_origen:
    if not os.path.exists(carpeta_origen):
        st.error("La ruta ingresada no existe.")
    else:
        archivos_txt = [f for f in os.listdir(carpeta_origen) if f.endswith(".TXT")]
        if not archivos_txt:
            st.warning("No se encontraron archivos .TXT en la carpeta.")
        else:
            archivo_salida = os.path.join(carpeta_origen, "archivo_unido.txt")
            with open(archivo_salida, "w", encoding="utf-8") as salida:
                # Escribir encabezado fijo
                salida.write(ENCABEZADO + "\n")

                for nombre_archivo in archivos_txt:
                    ruta_completa = os.path.join(carpeta_origen, nombre_archivo)
                    with open(ruta_completa, "r", encoding="utf-8") as archivo:
                        lineas = archivo.readlines()[1:]  # Omitir encabezado original

                        for linea in lineas:
                            linea = linea.strip()
                            if not linea:
                                continue
                            columnas = linea.split("|")
                            # Eliminar vacíos por pipes inicial/final
                            columnas = [c for c in columnas if c != ""]
                            if len(columnas) < NUM_COLUMNAS:
                                columnas += ["" for _ in range(NUM_COLUMNAS - len(columnas))]
                            elif len(columnas) > NUM_COLUMNAS:
                                columnas = columnas[:NUM_COLUMNAS]
                            salida.write("|".join(columnas) + "|\n")

            st.success(f"Archivos unidos y ajustados correctamente en: {archivo_salida}")
            with open(archivo_salida, "r", encoding="utf-8") as f:
                contenido = f.read()
            st.text_area("Vista previa del archivo unido", value=contenido[:5000], height=300)
