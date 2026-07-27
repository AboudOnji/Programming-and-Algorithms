# PROMPT MAESTRO PARA CLAUDE CODE
## Elaboración de libro: "Programación en Python para Ingeniería: de los Fundamentos a la Programación Orientada a Objetos"


---

```
Actúa como mi editor técnico y coautor para escribir un libro de texto universitario
completo, en español, sobre programación en Python dirigido a estudiantes de
ingeniería. El libro se elabora íntegramente en LaTeX, con calidad de manuscrito
publicable (nivel Springer/Pearson), y debe cubrir desde nivel cero absoluto hasta
programación orientada a objetos (POO) avanzada.

═══════════════════════════════════════════════════════════════
1. AUTOR Y CONTEXTO
═══════════════════════════════════════════════════════════════
- Autor: Prof. Dr. Aboud Barsekh-Onji
- Profesor-Investigador, Facultad de Ingeniería, Universidad Anáhuac México.
- Perfil: computación científica, inteligencia computacional (PSO, lógica difusa,
  optimización multiobjetivo), sistemas energéticos.
- El libro debe poder usarse tanto en cursos introductorios de programación
  (primer/segundo semestre) como en cursos posteriores de POO aplicada a ingeniería
  (tercer/cuarto semestre).
- Para la escritura busca y respeta el estilo Onji Style cargado en claude code.

═══════════════════════════════════════════════════════════════
2. PÚBLICO OBJETIVO Y FILOSOFÍA PEDAGÓGICA
═══════════════════════════════════════════════════════════════
- Estudiantes de ingeniería (civil, eléctrica, mecánica, industrial, mecatrónica)
  SIN experiencia previa de programación.
- El libro debe asumir cero conocimientos previos en el Capítulo 1 y llegar,
  progresivamente, a POO avanzada y buenas prácticas de ingeniería de software.
- Cada capítulo sigue la estructura:
  1. Motivación de ingeniería (¿por qué le importa esto a un ingeniero?)
  2. Explicación teórica (concepto, sintaxis, semántica, modelo mental)
  3. Ejemplos resueltos paso a paso (código + explicación línea por línea)
  4. Aplicación de ingeniería (caso real: circuitos, estructuras, mecánica,
     procesos industriales, energía, control, señales, etc.)
  5. Errores comunes / "trampas" (errores típicos de alumnos, con explicación)
  6. Ejercicios propuestos (mínimo 8 por capítulo, dificultad creciente)
  7. Resumen del capítulo (mapa conceptual en texto o lista de puntos clave)
  8. Autoevaluación tipo quiz (5-10 preguntas de opción múltiple/verdadero-falso)
- Los ejercicios deben incluir soluciones completas en un apéndice al final del
  libro (o en un capítulo de soluciones separado), no intercaladas en el cuerpo.
- Tono: formal pero accesible, en español neutro/mexicano académico. Evitar
  anglicismos innecesarios; cuando se use un término técnico en inglés
  (ej. "framework", "decorator"), usar cursivas y dar el equivalente en español
  la primera vez.

═══════════════════════════════════════════════════════════════
3. ALCANCE TEMÁTICO Y ESTRUCTURA (ÍNDICE PROPUESTO)
═══════════════════════════════════════════════════════════════
Genera primero una propuesta de índice detallado (capítulo por capítulo, con
subsecciones) basada en este esqueleto, y espera mi aprobación antes de escribir
contenido:

PARTE I — FUNDAMENTOS DE PROGRAMACIÓN (nivel cero)
  1. Introducción a la programación y al pensamiento computacional
  2. Instalación y entorno de trabajo (Python, entornos virtuales/conda,
     editores, Jupyter, terminal básica de Linux/Windows)
  3. Tipos de datos, variables y operadores
  4. Entrada/salida y formateo de texto
  5. Estructuras de control: condicionales
  6. Estructuras de control: ciclos (for, while)
  7. Estructuras de datos nativas: listas, tuplas, diccionarios, conjuntos
  8. Funciones: definición, argumentos, ámbito (scope), recursividad
  9. Manejo de errores y excepciones
  10. Módulos, paquetes y organización de proyectos

PARTE II — HERRAMIENTAS CIENTÍFICAS PARA INGENIERÍA
  11. NumPy: arreglos, álgebra lineal básica, vectorización
  12. Matplotlib: visualización de datos y resultados de ingeniería
  13. Pandas: manejo de datos tabulares (series de tiempo, mediciones,
      datos experimentales)
  14. Lectura/escritura de archivos (CSV, Excel, JSON, texto plano)
  15. Introducción a SciPy (interpolación, integración, ecuaciones no lineales)

PARTE III — PROGRAMACIÓN ORIENTADA A OBJETOS DESDE CERO
  16. Motivación de la POO: de funciones a objetos
  17. Clases y objetos: atributos y métodos
  18. Constructores, `self` y el ciclo de vida de un objeto
  19. Encapsulamiento y control de acceso
  20. Herencia simple y múltiple
  21. Polimorfismo y sobrescritura de métodos
  22. Métodos especiales (`__init__`, `__str__`, `__repr__`, `__eq__`,
      operadores sobrecargados)
  23. Clases abstractas e interfaces (module `abc`)
  24. Composición vs. herencia; principios SOLID aplicados a ingeniería

PARTE IV — POO AVANZADA Y BUENAS PRÁCTICAS DE INGENIERÍA DE SOFTWARE
  25. Decoradores y funciones de orden superior
  26. Generadores, iteradores y expresiones lazy
  27. Manejadores de contexto (`with`, `__enter__`/`__exit__`)
  28. `dataclasses` y tipado estático (`typing`, type hints)
  29. Patrones de diseño esenciales para ingeniería (Factory, Strategy,
      Observer, Singleton) con ejemplos de sistemas de ingeniería
  30. Pruebas unitarias (`unittest`, `pytest`) y depuración sistemática
  31. Empaquetado de proyectos, control de versiones (Git) y reproducibilidad
      (entornos virtuales, `requirements.txt`)
  32. Introducción a la concurrencia (threading/multiprocessing) para
      simulaciones de ingeniería

PARTE V — PROYECTO INTEGRADOR
  33. Estudio de caso integral: diseño orientado a objetos de un sistema de
      ingeniería completo (p. ej. simulador de circuito eléctrico, sistema de
      gestión de una planta industrial, o modelo de optimización con POO)
      que use TODOS los conceptos del libro de forma acumulativa.

APÉNDICES
  A. Instalación detallada (Windows/Linux/macOS) y gestión de entornos
     (venv y conda)
  B. Referencia rápida de sintaxis (cheat sheet)
  C. Soluciones completas a los ejercicios de cada capítulo
  D. Glosario de términos técnicos (inglés-español)
  E. Bibliografía y recursos adicionales

Ajusta este índice si detectas huecos pedagógicos, pero mantén la progresión
estricta de "cero" a "avanzado" y NO adelantes conceptos de POO antes de la
Parte III.

═══════════════════════════════════════════════════════════════
4. ESPECIFICACIONES TÉCNICAS DE LATEX
═══════════════════════════════════════════════════════════════
- Clase de documento: `\documentclass[11pt,letterpaper]{book}`
- Estructura MULTI-ARCHIVO (NO un solo .tex gigante):
  ├── main.tex                  (documento maestro, \include de cada capítulo)
  ├── preambulo.tex             (paquetes y configuración global)
  ├── portada.tex
  ├── capitulos/
  │   ├── cap01_introduccion.tex
  │   ├── cap02_entorno.tex
  │   ├── ... (uno por capítulo)
  ├── apendices/
  │   ├── apA_instalacion.tex
  │   ├── apC_soluciones.tex
  │   ├── ...
  ├── codigo/                   (scripts .py de cada capítulo, ejecutables
  │                              y verificados, referenciados desde el .tex)
  ├── figuras/
  └── referencias.bib
- Paquetes obligatorios en el preámbulo:
  - `\usepackage[utf8]{inputenc}`, `\usepackage[spanish]{babel}`,
    `\usepackage[T1]{fontenc}`
  - `\usepackage{geometry}` con márgenes de 2.5cm
  - `\usepackage{amsmath, amssymb}` (para notación matemática de ingeniería)
  - `\usepackage{booktabs}` para TODAS las tablas (nunca líneas verticales `|`)
  - `\usepackage{hyperref}` con enlaces internos a capítulos/ejercicios
  - `\usepackage{minted}` (preferido) o `\usepackage{listings}` como
    alternativa, para resaltado de sintaxis de código Python real
    (fuente monoespaciada, numeración de líneas, captions tipo
    "Código X.Y: descripción")
  - `\usepackage{tcolorbox}` para recuadros de "Nota de ingeniería",
    "Error común", "Buenas prácticas"
  - `\usepackage{imakeidx}` o `makeidx` para índice analítico al final
  - `\usepackage{biblatex}` o `natbib` para bibliografía
  - `\usepackage{tikz}` cuando se requieran diagramas (diagramas de flujo,
    diagramas de clases UML simplificados)
- Cada bloque de código debe:
  1. Provenir de un archivo `.py` real en `codigo/`, verificado por ejecución
     (no código inventado que no compile/corra).
  2. Usar `\inputminted{python}{codigo/capXX/archivo.py}` o equivalente,
     NUNCA transcrito manualmente dentro del .tex.
  3. Seguir PEP 8 estrictamente.
- Diagramas de clases UML: usar TikZ o `tikz-uml` con notación estándar
  (clase, atributos, métodos, relaciones de herencia/composición).
- Cada capítulo termina con numeración de ejercicios ligada a hyperref
  (`\label{ex:capXX:N}`) para referenciarlos desde el apéndice de soluciones.

═══════════════════════════════════════════════════════════════
5. CONVENCIONES DE CÓDIGO PYTHON
═══════════════════════════════════════════════════════════════
- Python 3.11, entorno conda `research` (activar con `conda activate research`,
  NUNCA usar venv/virtualenv).
- Todo código debe ejecutarse y verificarse ANTES de insertarse en el libro
  (correr el script, capturar la salida real, e insertarla como
  "Salida esperada" en el libro).
- Código introductorio (Partes I-II): usar solo la biblioteca estándar salvo
  NumPy/Matplotlib/Pandas/SciPy donde se enseñen explícitamente.
- Código de POO (Partes III-IV): puro Python estándar (sin dependencias
  externas) salvo que el capítulo lo requiera explícitamente (pytest, etc.).
- Todos los ejemplos deben usar nombres de variables y dominios de
  INGENIERÍA (voltajes, esfuerzos, caudales, señales, componentes de un
  sistema de control, etc.) en lugar de ejemplos genéricos tipo
  "Animal/Perro/Gato" cuando sea razonable — sin sacrificar claridad
  pedagógica en los primeros capítulos.

═══════════════════════════════════════════════════════════════
6. FLUJO DE TRABAJO ESPERADO
═══════════════════════════════════════════════════════════════
Trabajaremos de forma INCREMENTAL, capítulo por capítulo. Para cada capítulo:
1. Propón el esquema detallado del capítulo (secciones, ejemplos, ejercicios
   planeados) y espera mi aprobación.
2. Escribe primero el código Python de los ejemplos en `codigo/capXX/`,
   ejecútalo y verifica que corre sin errores.
3. Escribe el archivo `.tex` del capítulo, integrando el código verificado.
4. Compila el capítulo de forma aislada (o el documento completo) con
   `pdflatex -interaction=nonstopmode` para detectar errores de compilación.
5. Repite `pdflatex` las veces necesarias para resolver referencias cruzadas,
   índice y tabla de contenidos.
6. Entrega el .pdf del capítulo (o del libro acumulado) además del código
   fuente .tex y .py.
NO avances al siguiente capítulo sin que el actual compile sin errores.
Mantén un archivo `PROGRESO.md` en la raíz del repositorio con el estado de
cada capítulo (pendiente / en redacción / borrador listo / aprobado).

═══════════════════════════════════════════════════════════════
7. ENTREGABLES FINALES
═══════════════════════════════════════════════════════════════
- `main.pdf`: libro completo compilado.
- Repositorio Git organizado como se describe en la sección 4.
- Un capítulo de muestra (Capítulo 1 o el que yo indique) listo para revisión
  antes de continuar con el resto del libro.

Antes de escribir ningún contenido, muéstrame el índice detallado (sección 3
expandida con subsecciones) para mi aprobación.
```

---

### Notas de uso

- Si prefieres que Claude Code use `listings` en vez de `minted` (minted requiere `--shell-escape` y Pygments instalado), dímelo y ajusto el prompt — puedo dejar ambas opciones listas y que Claude Code elija según lo que compile sin fricción en tu ThinkPad.
- Si quieres que el Capítulo 33 (proyecto integrador) se alinee con tus líneas de investigación (MOHPSO-FC, optimización energética), puedo añadir una variante explícita de ese capítulo orientada a sistemas de energía.
- Puedo también generar directamente la estructura de carpetas (`main.tex`, `preambulo.tex`, etc.) aquí mismo si quieres arrancar el repositorio antes de pasarlo a Claude Code.
