
# :busts_in_silhouette: Ejercicio grupal

## :dart: Objetivo

Desarrollar en equipo una **aplicación en Django** que permita a los usuarios registrar eventos. A través de este ejercicio, practicarás:

- Creación, validación y procesamiento de formularios en Django
- Uso de plantillas reutilizables
- Vinculación con Modelos

---

## :information_source: Contexto

**Aplicación de Registro de Eventos:**

Se desarrollará una aplicación donde los usuarios podrán registrar eventos con la siguiente información:

- Nombre del evento
- Fecha
- Ubicación
- Lista de participantes (cada uno con nombre y correo electrónico)

---

## :clipboard: Requisitos

### 1. Formulario de Registro de Eventos

El formulario debe permitir registrar los siguientes datos:

- **Nombre del Evento** (`CharField`, obligatorio)
- **Fecha** (`DateField`, obligatorio)
- **Ubicación** (`CharField`, opcional)

**Validaciones:**

- La fecha del evento debe ser **futura**
- El nombre del evento no debe superar **100 caracteres**

### 2. Formulario para Participantes

Debe permitir agregar múltiples participantes al evento, con los siguientes campos:

- **Nombre del Participante** (`CharField`, obligatorio)
- **Correo Electrónico** (`EmailField`, obligatorio)

### 3. Uso de FormClass de Django

- Crear una `FormClass` para el formulario de eventos
- Crear una `FormClass` para el formulario de participantes


---

## :triangular_ruler: Vistas y Templates

- Enlazar ambos formularios con la **vista correspondiente**
- Crear una vista para manejar:
	- Solicitud **GET** (mostrar los formularios)
	- Solicitud **POST** (procesar los datos)
- Mostrar **errores de validación** debajo de los campos incorrectos
- Utilizar **plantillas reutilizables** para el formulario de eventos y el de participantes

---

## :warning: Validación y Manejo de Errores

- Si el formulario no es válido, mostrar **mensajes de error** adecuados
- Si el registro es exitoso, mostrar un **mensaje de confirmación**

---

## :art: Uso de Plantillas Reutilizables

- Diseñar un **template base** para los formularios
- Usar **bloques** en la plantilla para modificar el contenido de cada formulario específico

---

## :package: Entrega

- Entregar un **archivo zip** con todos los archivos del proyecto o un **repositorio Github**
- **Duración:** 1 jornada de clases
- **Ejecución:** Grupal