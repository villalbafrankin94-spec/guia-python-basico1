"""ejercicios_guias_python_36.py
Soluciones a los 36 ejercicios extraídos de las dos guías.
"""


# 1. [Principiantes] Variables básicas

nombre = "Lucía"
edad = 28
print(f"Nombre: {nombre}")
print(f"Edad: {edad}")


# 2. [Principiantes] Calculadora básica

a = float(input("a: "))
b = float(input("b: "))
print("Suma:", a+b)
print("Resta:", a-b)
print("Multiplicación:", a*b)
print("División:", a/b if b != 0 else "Error: división por cero")


# 3. [Principiantes] Interacción y operaciones

base = float(input("Base: "))
exp = int(input("Exponente: "))
print(f"{base} ** {exp} = {base ** exp}")


# 4. [Principiantes] Condicionales

n = float(input("Número: "))
if n > 0:
    print("Positivo")
elif n < 0:
    print("Negativo")
else:
    print("Cero")


# 5. [Principiantes] Listas y menú

tareas = []
tareas.append("Aprender Python")
tareas.append("Practicar ejercicios")
for i, t in enumerate(tareas,1):
    print(i, t)


# 6. [Principiantes] Trabajo con listas

nums = [4,2,7,2,4,9]
nums = sorted(set(nums))
print(nums)


# 7. [Principiantes] Diccionarios (agenda)

contacto = {"nombre":"Ana","telefono":"555-1234"}
print(f"{contacto['nombre']} - {contacto['telefono']}")


# 8. [Principiantes] Funciones (modularizar)

def saludar(nombre):
    return f"Hola, {nombre}!"

print(saludar("María"))


# 9. [Principiantes] Manejo de archivos

nombres = ["Ana","Luis","Sofía"]
with open("/mnt/data/nombres.txt","w",encoding="utf-8") as f:
    for n in nombres:
        f.write(n + "\n")
with open("/mnt/data/nombres.txt","r",encoding="utf-8") as f:
    print(f.read())


# 10. [Principiantes] Excepciones

try:
    x = int(input("Introduce un entero: "))
    print("Ingresaste:", x)
except ValueError:
    print("Error: no es un entero")


# 11. [Principiantes] Simulador con listas

import random
nums = [random.random() for _ in range(10)]
print(sum(nums)/len(nums))


# 12. [Principiantes] Simulaciones (Monte Carlo)

import random, math
def approx_pi(trials=10000):
    inside = 0
    for _ in range(trials):
        x,y = random.random(), random.random()
        if x*x + y*y <= 1:
            inside += 1
    return (inside / trials) * 4
print(approx_pi(5000))


# 13. [Principiantes] JSON básico

import json
d = {'nombre':'Pablo','edad':31}
with open('/mnt/data/p.json','w',encoding='utf-8') as f:
    json.dump(d,f,ensure_ascii=False,indent=2)
with open('/mnt/data/p.json','r',encoding='utf-8') as f:
    print(json.load(f))


# 14. [CursoCompleto] Operadores y cálculos

a = float(input("a: "))
b = float(input("b: "))
print("a+b=", a+b)
print("a-b=", a-b)
print("a*b=", a*b)
print("a**b=", a**b)


# 15. [CursoCompleto] Condicionales avanzadas

s = input("Texto: ").replace(" ","").lower()
if s == s[::-1]:
    print("Palindrome")
else:
    print("No es palindrome")


# 16. [CursoCompleto] Listas dinámicas

nums = [float(input(f"n{i+1}: ")) for i in range(5)]
print(sorted(nums, reverse=True))


# 17. [CursoCompleto] Tuplas y uso

import math
x,y = map(float, input("x y: ").split())
print(math.hypot(x,y))


# 18. [CursoCompleto] Diccionarios avanzados

from collections import Counter
text = input("Texto: ")
freq = Counter(text.split())
print(freq)


# 19. [CursoCompleto] Funciones avanzadas

def fib(n):
    a,b = 0,1
    res = []
    for _ in range(n):
        res.append(a)
        a,b = b,a+b
    return res
print(fib(10))


# 20. [CursoCompleto] Archivos CSV/JSON

import csv
tot = {}
with open('/mnt/data/ventas.csv','w',newline='',encoding='utf-8') as f:
    f.write('producto,importe\nA,10\nB,20\nA,5\n')
with open('/mnt/data/ventas.csv','r',encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for r in reader:
        prod = r['producto']; imp = float(r['importe'])
        tot[prod] = tot.get(prod,0) + imp
print(tot)


# 21. [CursoCompleto] Excepciones robustas

try:
    with open('/mnt/data/noexiste.txt','r') as f:
        print(f.read())
except FileNotFoundError:
    print("Archivo no encontrado")


# 22. [CursoCompleto] POO básico

class Rectangulo:
    def __init__(self,w,h): self.w=w; self.h=h
    def area(self): return self.w*self.h
r=Rectangulo(3,4); print(r.area())


# 23. [CursoCompleto] POO avanzado

class Empleado:
    def __init__(self,n,sal): self.n=n; self.sal=sal
    def anual(self): return self.sal*12
class Manager(Empleado):
    def __init__(self,n,sal,bonus): super().__init__(n,sal); self.bonus=bonus
    def anual(self): return super().anual() + self.bonus
m=Manager('Ana',2000,5000); print(m.anual())


# 24. [CursoCompleto] Regex

import re
text = "contacto: ana@mail.com, pepe@ejemplo.org"
emails = re.findall(r"[\w\.-]+@[\w\.-]+", text)
print(emails)


# 25. [CursoCompleto] APIs y requests

import requests
r = requests.get('https://httpbin.org/get')
print(r.status_code, r.json().get('url'))


# 26. [CursoCompleto] SQLite básico

import sqlite3
con = sqlite3.connect('/mnt/data/demo.db')
cur = con.cursor()
cur.execute('CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, name TEXT)')
cur.execute("INSERT INTO users(name) VALUES('Luis')")
con.commit()
cur.execute("SELECT * FROM users")
print(cur.fetchall())
con.close()


# 27. [CursoCompleto] Matplotlib básico

import matplotlib.pyplot as plt
plt.plot([1,2,3],[4,5,6])
plt.savefig('/mnt/data/graf.png')
print('grafico guardado')


# 28. [CursoCompleto] Gráficos avanzados

import random
import matplotlib.pyplot as plt
data = [random.gauss(0,1) for _ in range(1000)]
plt.hist(data,bins=30)
plt.savefig('/mnt/data/hist.png')
print('hist guardado')


# 29. [CursoCompleto] Automatización

import time
for i in range(2):
    print('tick', i)
    time.sleep(0.1)


# 30. [CursoCompleto] Web scraping

from bs4 import BeautifulSoup
import requests
r = requests.get('https://httpbin.org/html')
soup = BeautifulSoup(r.text,'html.parser')
print(soup.title.string)


# 31. [CursoCompleto] Debugging / PDB

# demo: import pdb; pdb.set_trace(); x=1


# 32. [CursoCompleto] ML básico

from sklearn.linear_model import LinearRegression
import numpy as np
X = np.array([[1],[2],[3],[4]])
y = np.array([2,4,6,8])
m = LinearRegression().fit(X,y)
print(m.coef_, m.intercept_)


# 33. [CursoCompleto] Flask CRUD simple

from flask import Flask
app = Flask(__name__)
@app.route('/')
def home(): return 'Hola Flask'
# app.run()  # not launched in demo


# 34. [CursoCompleto] Tkinter GUI

import tkinter as tk
root = tk.Tk()
btn = tk.Button(root, text='Pulsar', command=lambda: print('OK'))
# root.mainloop()  # not launched in demo


# 35. [CursoCompleto] Testing básico

def suma(a,b): return a+b
assert suma(2,3)==5
print('test ok')


# 36. [CursoCompleto] Deploy básico (nota)

# Recomendación: crear requirements.txt y usar gunicorn/uwsgi para deploy

