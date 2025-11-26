import tkinter as tk
from tkinter import messagebox
import psutil
import requests
import configparser
import threading
import time

# Leer configuración
config = configparser.ConfigParser()
config.read("config.ini")

SERVER_URL = config["SERVER"]["url"]
INTERVALO = int(config["APP"]["intervalo_segundos"])

# Variable de control del hilo
enviando = False

def obtener_datos():
    conexiones = len(psutil.net_connections())
    procesos = len(psutil.pids())
    return {"conexiones": conexiones, "procesos": procesos}

def enviar_datos():
    global enviando
    while enviando:
        datos = obtener_datos()
        try:
            requests.post(SERVER_URL, json=datos)
            texto.set(f"Enviado: {datos}")
        except:
            texto.set("❌ No se pudo enviar al servidor.")
        time.sleep(INTERVALO)

def iniciar_envio():
    global enviando
    if not enviando:
        enviando = True
        hilo = threading.Thread(target=enviar_datos)
        hilo.daemon = True
        hilo.start()
        texto.set("🚀 Envío iniciado.")
    else:
        messagebox.showinfo("Info", "Ya se está enviando.")

def detener_envio():
    global enviando
    enviando = False
    texto.set("⛔ Envío detenido.")

# Interfaz Tkinter
ventana = tk.Tk()
ventana.title("Monitor de Conexiones y Procesos")
ventana.geometry("400x250")

texto = tk.StringVar()
texto.set("Listo para iniciar.")

etiqueta = tk.Label(ventana, textvariable=texto, wraplength=350)
etiqueta.pack(pady=20)

btn_iniciar = tk.Button(ventana, text="Iniciar reporte", command=iniciar_envio, bg="lightgreen", width=20)
btn_iniciar.pack(pady=5)

btn_detener = tk.Button(ventana, text="Detener reporte", command=detener_envio, bg="lightcoral", width=20)
btn_detener.pack(pady=5)

ventana.mainloop()
