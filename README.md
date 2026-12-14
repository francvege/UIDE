[README.md](https://github.com/user-attachments/files/36299584/README.md)# Generador de Contraseñas Seguras

Proyecto integrador de **Lógica de Programación** — Universidad Internacional del Ecuador (UIDE)

| Datos del proyecto | Detalle |
| :--- | :--- |
| **Integrante** | Francis Patricio Cepeda Quinchiguango |
| **Carrera** | Ingeniería en Software |
| **Fecha de entrega** | 13 de diciembre de 2026 |
| **Lenguaje y entorno** | Python 3 (consola / CLI) y módulo estándar `secrets` |

---

## Introducción y objetivo

La digitalización de servicios educativos, financieros y personales exige proteger las cuentas digitales mediante credenciales robustas. Muchas personas siguen utilizando claves cortas, predecibles o repetidas entre plataformas, lo que facilita accesos no autorizados.

El objetivo de este proyecto es desarrollar una herramienta de consola en **Python** que genere contraseñas criptográficamente seguras y personalizables en longitud, evitando caracteres visualmente ambiguos (`l`, `I`, `1`, `O`, `0`) y aplicando validación de entradas, estructuras de control y diseño modular.

---

## Funcionalidades

* **Longitud personalizable:** Permite solicitar cualquier longitud entera positiva para la contraseña.
* **Validación robusta de entradas:** Captura errores de formato (`ValueError`) y rechaza números menores o iguales a cero sin detener la ejecución.
* **Depuración de ambigüedad visual:** Excluye caracteres fáciles de confundir al leer o transcribir (`l`, `I`, `1`, `O`, `0`).
* **Aleatoriedad criptográfica:** Utiliza `secrets.randbelow()` y `secrets.choice()` junto con una estructura condicional de 7 ramas para equilibrar letras minúsculas, mayúsculas, dígitos y símbolos.
* **Alerta preventiva de seguridad:** Advierte al usuario cuando la longitud elegida es inferior a **12 caracteres**.
* **Sesión continua:** Permite generar múltiples contraseñas consecutivas en una misma ejecución hasta que el usuario decida salir.

---

## Ejecución

Con **Python 3** instalado (no requiere librerías externas de terceros), abre una terminal en la carpeta del repositorio y ejecuta:

```bash
python Generador_terminado.py
```

*(Nota: Asegúrate de que el archivo incluya la llamada `if __name__ == "__main__": main()` al final para iniciar automáticamente la ejecución).*

---

## Uso

1. Ejecuta el programa en la consola (`python Generador_terminado.py`).
2. Ingresa la **longitud deseada** (número entero mayor que `0`) cuando el sistema lo solicite.
3. Si ingresas un valor menor a `12`, el sistema mostrará un aviso preventivo recomendando al menos 12 caracteres.
4. Visualiza la **contraseña generada** en pantalla.
5. Responde `s` si deseas generar otra contraseña o `n` (cualquier otra tecla) para finalizar el programa.

---

## Diseño del sistema

El repositorio documenta el desarrollo progresivo del proyecto a través de sus artefactos de análisis, diseño e implementación:

* **Diagrama de flujo del algoritmo** (flujo principal de sesión, validación y generación).
* **Código fuente estructurado** (`Generador_terminado.py`).
* **Informe técnico del proyecto** (documentación bajo normas APA 7).

---

## Arquitectura modular

A diferencia de una aplicación dividida en múltiples archivos físicos, este proyecto organiza toda su lógica de manera limpia y modular dentro de un único script (`Generador_terminado.py`) mediante funciones con anotaciones de tipo explícitas:

```text
                ┌─────────────────────┐
                │      main()         │
                │  Control de sesión  │
                └──────────┬──────────┘
                           │
           ┌───────────────┴───────────────┐
           ▼                               ▼
┌─────────────────────┐         ┌─────────────────────────┐
│ solicitar_longitud()│         │  generar_password()     │
│ Validación try/     │         │  Selección aleatoria    │
│ except + bucle      │         │  con secrets (7 ramas)  │
└─────────────────────┘         └─────────────────────────┘
```

### Responsabilidad de cada componente

| Elemento / Función | Firma | Responsabilidad |
| :--- | :--- | :--- |
| **Constantes de caracteres** | `MINUSCULAS`, `MAYUSCULAS`, `DIGITOS`, `SIMBOLOS`, `TODOS` | Definen los conjuntos de caracteres disponibles excluyendo símbolos visualmente ambiguos (`l`, `I`, `1`, `O`, `0`). |
| **`solicitar_longitud()`** | `() -> int` | Solicita la longitud deseada, valida que sea un entero positivo (`> 0`) y maneja errores `ValueError` mediante un bucle `while True`. |
| **`generar_password()`** | `(longitud: int) -> str` | Construye la contraseña carácter por carácter usando `secrets.randbelow(7) + 1` y una estructura `if / elif / else` de 7 ramas con `secrets.choice()`. |
| **`main()`** | `() -> None` | Coordina el ciclo principal de ejecución, muestra la advertencia de seguridad si `longitud < 12`, imprime la clave y gestiona la continuidad de la sesión. |

---

## Lógica de generación

1. El programa define cuatro subconjuntos depurados (`MINUSCULAS`, `MAYUSCULAS`, `DIGITOS`, `SIMBOLOS`) y su concatenación (`TODOS`).
2. Dentro de `generar_password()`, un ciclo `while i <= longitud` obtiene un entero aleatorio seguro entre `1` y `7` mediante `secrets.randbelow(7) + 1`.
3. Una estructura condicional de siete ramas selecciona un carácter aleatorio (`secrets.choice()`): prioriza letras minúsculas y mayúsculas (ramas `1`, `2`, `5` y `6`), dígitos (rama `3`), símbolos (rama `4`) y el conjunto completo `TODOS` (rama `7`).
4. Al completar la longitud solicitada, retorna la cadena resultante para su visualización en consola.

---

## Alcance y privacidad

* La aplicación funciona **100 % en local** desde la línea de comandos (CLI) y no envía contraseñas ni datos a servidores externos.
* No almacena ni guarda historial de contraseñas en disco; una vez cerrada la consola, la clave generada deja de existir en memoria.

