# GA1-220501093-04-AA1-EV04 -- Fundamentos de Python: Clases, Objetos y Encapsulación

Este repositorio contiene el desarrollo de la actividad integradora del
curso **Fundamentos de Python**, que incluye la replicación de ejemplos
de clases y objetos, ejercicios de encapsulación, y el proyecto final:
**Sistema de Préstamos de Equipos**.

------------------------------------------------------------------------

## Descripción de la actividad

Cada aprendiz replicó en proyectos de Python los ejemplos presentados en
el material didáctico suministrado por el instructor sobre **clases,
objetos y encapsulación**.\
Posteriormente, se desarrollaron proyectos independientes para cada caso
del **Taller de Clases y Objetos** y del **Taller de Encapsulación**,
validando su funcionamiento en consola.

Finalmente, como actividad integradora, se implementó el **Reto**,
aplicando los conocimientos de Programación Orientada a Objetos (POO) en
el proyecto de clase **Sistema de Préstamos de Equipos**, incorporando:

-   Definición de clases principales como `Equipo`, `Usuario` y
    `Prestamo`.
-   Encapsulación de atributos sensibles (estado de préstamo,
    disponibilidad).
-   Métodos que permiten registrar, consultar, modificar y devolver
    préstamos.
-   Gestión de colecciones (listas y diccionarios) para organizar la
    información.

------------------------------------------------------------------------

## Diseño de Clases y Encapsulación

El proyecto final aplica los conceptos de **POO** de la siguiente
manera:

-   **Clases principales**:
    -   `Equipo`: representa cada dispositivo con atributos como nombre
        y disponibilidad.
    -   `Usuario`: identifica a la persona que solicita un préstamo.
    -   `Prestamo`: registra la relación entre usuario y equipo,
        incluyendo fecha y estado.
-   **Encapsulación**:
    -   Los atributos sensibles (`_disponible`, `_estado_prestamo`) se
        manejan como privados.
    -   Métodos públicos (`prestar()`, `devolver()`,
        `consultar_estado()`) permiten modificar o consultar el estado
        de forma controlada.
-   **Gestión de colecciones**:
    -   Se utilizan **listas** para almacenar préstamos.
    -   Se emplean **diccionarios** para organizar el inventario de
        equipos.

Este diseño asegura modularidad, claridad y protección de datos
internos.\
En una versión futura, este sistema puede evolucionar hacia un modelo
más avanzado con **herencia y polimorfismo**.

------------------------------------------------------------------------

## Ejemplos de ejecución

### Menú principal

``` text
=== Sistema de Préstamos de Equipos ===

1. Ver equipos disponibles
2. Registrar préstamo
3. Devolver equipo
4. Ver historial de préstamos
5. Agregar nuevo equipo
6. Salir

Seleccione una opción (1-6):
```

### Registrar un préstamo

``` text
Ingrese el nombre exacto del equipo a prestar: Laptop Dell
Ingrese el nombre del usuario: Ana

✅ Préstamo registrado: Laptop Dell → Ana (2026-08-15 19:45)
```

### Devolver un equipo

``` text
Ingrese el nombre exacto del equipo a devolver: Laptop Dell

✅ Equipo devuelto: Laptop Dell
```

### Ver historial

``` text
=== Historial de Préstamos ===

Equipo: Laptop Dell
- Ana (2026-08-15 19:45)

Equipo: Proyector Epson
Sin préstamos registrados
```

------------------------------------------------------------------------

## Materiales de formación

-   Concepto teórico de **clase y objeto**.
-   Ejemplos de **encapsulación** en Python.
-   Talleres prácticos de POO.
-   Documentación oficial de Python.
-   Recursos de apoyo: W3Schools, RealPython.

------------------------------------------------------------------------

## Reflexión personal

Durante el desarrollo de esta actividad integradora enfrenté varios
retos y aprendizajes:

-   **Comprensión de POO**: Aprendí a diferenciar claramente entre
    clases, objetos y métodos, y cómo se relacionan en un sistema real.
-   **Encapsulación**: Fue un reto entender cómo proteger atributos
    sensibles y exponer solo lo necesario mediante métodos públicos.
-   **Gestión de colecciones**: La combinación de listas, tuplas y
    diccionarios me permitió organizar la información de manera
    eficiente.
-   **Integración práctica**: El proyecto final me mostró cómo aplicar
    teoría en un caso real, reforzando la importancia de modularidad y
    claridad en el código.
-   **Retos superados**: Validaciones de entrada, manejo de errores y
    diseño de un menú interactivo fueron aspectos clave que me ayudaron
    a mejorar mis habilidades.

Este proyecto consolidó mis conocimientos en **Python básico y POO**, y
me dio confianza para abordar proyectos más complejos en el futuro.

------------------------------------------------------------------------

## Evidencias de aprendizaje

El repositorio incluye:

-   Código fuente de los ejemplos replicados.
-   Proyectos desarrollados para cada taller.
-   Proyecto final del **Sistema de Préstamos de Equipos** con
    aplicación de POO.
-   Este **README.md** con explicación de la lógica aplicada, ejemplos
    de ejecución y reflexión personal.
