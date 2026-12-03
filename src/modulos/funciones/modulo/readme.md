# Modularidad 
la 'modularidad' consiste en dividir un programa grande en archivos pequeños y reutilizables llamados `modulos` cada modulo es simplemente un archivo `.py`
**ventajas** 
- `reutilizacion`escribes el codigo una vez y lo usas en muchos programas 
- `organizacion` cada archivo tiene una responsabilidad clara 
- `mantenimiento` es mas facil encontrar y corregir errore 
- `trabajo en equipo` cada persona puede desarrollar su propio modulo
## 1. crear un modulo 
basta con crear un archivo con la extension `.py` por ejemplo `matematicas.py`. 
## 2. importar un modulo principal

la manera de como reutilizamos los modulos haciendo de la palabra reservada `import` esto se debe declarar en el archivo donde reutilxaremos ciertas funciones o variables de un modulo completo usamos `import` 
`nombre_archivo`.
`matematicas.py`
```python
def suma (a,b):
    return a+b
def resta (a,b):   
    return a-b 
```
`main.py`
```python 
import matematicas 
### para hacer uso de una de las funciones tengo que acceder al archivo luego un punto y el nombre de dato, funcion que deseamos utilizar 
matematicas.resta(8,5)
```
## 3. importar solo lo nesesario(from.... import)
aveces es nesesario importar solo una parte del modulo esto se usa cuando deseamos utilizar partes especificas de un modulo pa esto usamos `from nombre_modulo import parte_especifica`
`matematicas.py`
```python
def resta (a,b)
    return a-b
def suma (a,b)
    return a+b
PI=3.1415
```
`main.py`
```python
import matematicas import PI 

```
## PAQUETES(carpetas de modulo)