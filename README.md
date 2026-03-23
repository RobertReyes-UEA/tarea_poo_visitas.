# Sistema de Registro de Visitantes

## Descripción

Este proyecto consiste en una aplicación de escritorio desarrollada en Python utilizando la librería Tkinter. Su finalidad es gestionar el registro de visitantes en una oficina mediante operaciones básicas CRUD (Crear, Leer y Eliminar), aplicando una arquitectura modular por capas.

El sistema permite separar claramente la lógica de negocio de la interfaz gráfica, siguiendo buenas prácticas de programación orientada a objetos.


## Arquitectura del Proyecto

El proyecto está estructurado de la siguiente manera:

visitas_app/

├── main.py
├── modelos/
│   └── visitante.py
├── servicios/
│   └── visita_servicio.py
└── ui/
    └── app_tkinter.py

* **Modelo:** Define la estructura del objeto Visitante.
* **Servicio:** Contiene la lógica de negocio y operaciones CRUD.
* **UI:** Maneja la interfaz gráfica con Tkinter.
* **Main:** Punto de entrada del sistema.

## Funcionalidades

* Registro de visitantes
* Visualización de datos en tabla (Treeview)
* Eliminación de registros seleccionados
* Limpieza de campos del formulario
* Validación de datos (campos obligatorios)

## Tecnologías utilizadas

* Python 3
* Tkinter (interfaz gráfica)
* ttk (componentes avanzados)

## Autor

Robert Reyes
