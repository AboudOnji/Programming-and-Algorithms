# PROGRESO — Programación en Python para Ingeniería

Estados posibles: `pendiente` / `en redacción` / `borrador listo` / `aprobado`

Última actualización: 2026-07-27

## Infraestructura

| Elemento | Estado |
|---|---|
| Índice detallado (00_INDICE_PROPUESTO.md) | aprobado |
| Andamiaje del repositorio (main.tex, preambulo.tex, portada.tex) | aprobado |
| Compilación del esqueleto vacío | aprobado |

## Parte I — Fundamentos de programación

| Cap. | Título | Estado |
|---|---|---|
| 1 | Introducción a la programación y al pensamiento computacional (ampliado: fusiona contenido de computadora/hardware/software, lenguajes, algoritmo formal, pseudocódigo, del manuscrito previo) | borrador listo |
| 2 | Instalación y entorno de trabajo (con transcripciones reales de terminal/conda/REPL verificadas en este equipo) | borrador listo |
| 3 | Tipos de datos, variables y operadores | pendiente |
| 4 | Entrada/salida y formateo de texto | pendiente |
| 5 | Estructuras de control: condicionales | pendiente |
| 6 | Estructuras de control: ciclos | pendiente |
| 7 | Estructuras de datos nativas | pendiente |
| 8 | Funciones | pendiente |
| 9 | Manejo de errores y excepciones | pendiente |
| 10 | Módulos, paquetes y organización de proyectos | pendiente |

## Parte II — Herramientas científicas para ingeniería

| Cap. | Título | Estado |
|---|---|---|
| 11 | NumPy | pendiente |
| 12 | Matplotlib | pendiente |
| 13 | Pandas | pendiente |
| 14 | Lectura/escritura de archivos | pendiente |
| 15 | Introducción a SciPy | pendiente |

## Parte III — POO desde cero

| Cap. | Título | Estado |
|---|---|---|
| 16 | Motivación de la POO | pendiente |
| 17 | Clases y objetos | pendiente |
| 18 | Constructores, `self` y ciclo de vida | pendiente |
| 19 | Encapsulamiento y control de acceso | pendiente |
| 20 | Herencia simple y múltiple | pendiente |
| 21 | Polimorfismo | pendiente |
| 22 | Métodos especiales | pendiente |
| 23 | Clases abstractas e interfaces | pendiente |
| 24 | Composición vs. herencia; SOLID | pendiente |

## Parte IV — POO avanzada y buenas prácticas

| Cap. | Título | Estado |
|---|---|---|
| 25 | Decoradores y funciones de orden superior | pendiente |
| 26 | Generadores, iteradores y expresiones lazy | pendiente |
| 27 | Manejadores de contexto | pendiente |
| 28 | Dataclasses y tipado estático | pendiente |
| 29 | Patrones de diseño esenciales | pendiente |
| 30 | Pruebas unitarias y depuración | pendiente |
| 31 | Empaquetado, Git y reproducibilidad | pendiente |
| 32 | Introducción a la concurrencia | pendiente |

## Parte V — Proyecto integrador

| Cap. | Título | Estado |
|---|---|---|
| 33 | Estudio de caso integral | pendiente |

## Apéndices

| Apéndice | Título | Estado |
|---|---|---|
| A | Instalación detallada y gestión de entornos | pendiente |
| B | Referencia rápida de sintaxis | pendiente |
| C | Soluciones completas a los ejercicios | pendiente |
| D | Glosario de términos técnicos | pendiente |
| E | Bibliografía y recursos adicionales | pendiente |

## Decisiones técnicas registradas

- Resaltado de código: `minted` (pygmentize 2.17.2 disponible en el sistema). Compilar con `-shell-escape`.
- Bibliografía: `biblatex` + `biber` (ambos disponibles en el sistema).
- Índice analítico: `imakeidx`.
- Recuadros: `tcolorbox` (notaingenieria, errorcomun, buenapractica).
- Pseudocódigo: `algorithm` + `algpseudocode` (flotante renombrado a "Algoritmo").
- Opción de babel `[spanish,es-noquoting,es-tabla]`: `es-tabla` renombra "Cuadro" → "Tabla" (convención de ingeniería mexicana).
- **`\spanishplainpercent` es obligatorio** en el preámbulo: sin él, `babel-spanish` redefine `\%` con espaciado automático y provoca el error "Incompatible glue units" en cualquier `\%` usado dentro de modo matemático (p. ej. `$\%\Delta V$`).
- **Nunca usar comillas rectas `"..."` en el cuerpo del texto**: `babel-spanish` las trata como carácter activo de atajos de acento (p. ej. `"c` puede producir `ç`) y corrompe el texto en silencio. Usar siempre comillas tipográficas `` `` `` y `''`.
- Diagramas: TikZ inline en `figuras/*.tex`, incluidos con `\input` (a veces envueltos en `\resizebox{\textwidth}{!}{...}` cuando el diagrama es ancho). No usar imágenes rasterizadas para diagramas de flujo/ciclos.
- **Opción de babel `[spanish,mexico]`** (reemplaza `[spanish,es-noquoting,es-tabla]`): la variante `mexico` de `babel-spanish` agrupa `es-tabla` + `es-noquoting` + `es-nodecimaldot`. Este último es clave: sin él, babel convierte automáticamente todos los puntos decimales en modo matemático a comas (`0.90`→`0,90`), lo cual choca visualmente con la salida real del intérprete de Python, que siempre usa punto. Con `mexico`, los números se muestran con punto decimal, coherente con el código y las salidas de terminal reproducidas en el libro.
- Estilo de capítulo heredado del manuscrito "Introduction to Programming" anterior del autor: `epigraph` (cita de apertura) + `lettrine` (letra capital en el primer párrafo) + `setspace` (interlineado 1.5). Cada capítulo nuevo debe abrir con `\epigraph{...}{...}` y un `\lettrine` en el primer párrafo para mantener consistencia.
- Se revisó el manuscrito previo `Book/ Introduction to Programming/` (capitulo0-4.tex, ~2000 líneas) como fuente de contenido a reutilizar. Las imágenes PNG de ese manuscrito (fotos, capturas de popularidad de lenguajes, diagramas posiblemente escaneados de otro libro) NO se reutilizan por origen incierto para un manuscrito publicable; los diagramas se recrean como TikZ original en `figuras/`.
- Advertencias benignas conocidas (no requieren acción): `LaTeX Font Warning: Size substitutions` (proviene de `lettrine` pidiendo tamaños de fuente no exactos) y `pdfTeX warning (dest): name{Hfootnote.1} has been referenced but does not exist` (ruido de hyperref con notas al pie dentro del primer párrafo con lettrine/epigraph).
- **Minted con opción `[chapter]`** (`\usepackage[chapter]{minted}`): numera los listados como "Código 2.1", "Código 2.2" por capítulo. Para que un `\inputminted` sea referenciable con `\ref{}`, debe envolverse en `\begin{listing}[h] ... \caption{...} \label{lst:capXX:nombre} \end{listing}` — `\inputminted[label=...]` por sí solo NO crea una etiqueta de hyperref, solo texto decorativo.
- **`\setminted[text]{linenos=false}`**: los bloques `\begin{minted}{text}` se usan exclusivamente para transcripciones de terminal/REPL en este libro, y no deben numerarse como si fueran código fuente.
- **No usar caracteres Unicode de dibujo de cajas** (`├──`, `└──`, `│`) en bloques de código/texto: pdflatex no los soporta por defecto y truena con "Unicode character not set up". Usar el estilo ASCII (`|--`, `` `-- ``) para árboles de directorios.
- **Ligadura `--` → guión largo dentro de `\texttt{}`**: LaTeX convierte `--` en un guión en `\texttt{conda --version}`, lo cual rompe la fidelidad de una bandera real de línea de comandos. Usar `\mintinline{text}{...}` en vez de `\texttt{}` para fragmentos de comando con doble guión.
- **Comillas rectas `"..."` fuera de bloques verbatim/minted siguen siendo peligrosas** (ver advertencia del Cap. 1): también aparecen dentro de `\texttt{}` normal en prosa (no solo en párrafos corridos). Si se necesita una comilla recta literal en `\texttt{}` (p. ej. `python3 -c "import pandas"`), usar `\textquotedbl` en vez de `"` directo, o mejor, usar `\mintinline{text}{...}` que no sufre el problema.
- No incluir rutas absolutas reales de la máquina del autor (`/home/usuario_real/...`) en transcripciones de terminal reproducidas en el libro; sustituir por un usuario genérico (`/home/usuario/...`).
