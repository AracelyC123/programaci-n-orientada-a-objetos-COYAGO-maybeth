# Gestión de mascotas: programación tradicional y POO

**Estudiante:** Maybeth Aracely Coyago Tuqueres

## Descripción

Este proyecto implementa dos programas en Python que registran y muestran el
nombre, la especie y la edad de mascotas:

- **Programación tradicional:** `programacion_tradicional/tradicional.py`
  utiliza funciones, variables y entrada por teclado para registrar una
  mascota, sin definir clases.
- **Programación orientada a objetos:** `programacion_poo/mascota.py` define la
  clase `Mascota`, sus atributos (`nombre`, `especie`, `edad`) y los métodos
  `mostrar_informacion()` y `hacer_sonido()`. El archivo
  `programacion_poo/main.py` solicita los datos, crea dos objetos y ejecuta sus
  métodos.

## Reflexión

En la programación tradicional, los datos se manejan por separado y las
funciones reciben esos datos para procesarlos. En la programación orientada a
objetos, los atributos y comportamientos relacionados se agrupan en una clase,
y cada objeto representa una mascota concreta. Esto hace más natural reutilizar
el mismo comportamiento para varias mascotas y permite ocultar los detalles de
implementación detrás de métodos sencillos, aplicando abstracción.

## Ejecución

Desde esta carpeta, ejecuta cada programa con Python 3:

```bash
python3 programacion_tradicional/tradicional.py
python3 programacion_poo/main.py
```
