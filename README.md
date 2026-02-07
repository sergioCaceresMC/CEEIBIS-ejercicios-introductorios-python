# Ejercicios de python

Estos son ejercicios para el taller de python en colaboración con IEEE y CEEIBIS en la ETSIT UPM.

## Instalación

Para instalar el repositorio con git ejecutamos los siguientes comandos:

```bash
git clone https://github.com/sergioCaceresMC/CEEIBIS-ejercicios-introductorios-python.git
cd ./CEEIBIS-ejercicios-introductorios-python
```

## Ejecución

Se ha incorporado una versión reducida de la librería lupaython. Esta librería permite ver el resumen de los test unitarios incorporados en el proyecto.
No es necesario ninguna librería extra además de las que se incluyen en la instalación de python.

Para ejecutar el programa de lupaython hay que ejecutar en la carpeta de raíz el siguiente programa:

```bash
python lupaython.py
```

## Resolución de ejercicios

Dentro de la carpeta src se encuentran los ejercicios propuestos. Para resolverlos solo hay que modificar los archivos internos dentro de las funciones "ejercicio_x" o similares.

```py
# Dado una lista de números "lista" (integer), encontrar todos los números pares y devolverlos en una lista como resultado

def ejercicio_1(lista):
    # TODO
    # Aquí hay que colocar el código propio
    pass

if __name__ == "__main__":
    prueba = [2,3,4,5,6,7,8,9,10]
    resultado = [1,4,6,8,10]
    print("resultado del programa:",ejercicio_1(prueba))
    print("resultado esperado:", resultado)

```
