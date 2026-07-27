# Índice detallado — Propuesta

## *Programación en Python para Ingeniería: de los Fundamentos a la Programación Orientada a Objetos*

Prof. Dr. Aboud Barsekh-Onji — Facultad de Ingeniería, Universidad Anáhuac México

Estado: **propuesta, pendiente de aprobación**. No se ha redactado contenido de ningún capítulo.

---

## PARTE I — FUNDAMENTOS DE PROGRAMACIÓN (nivel cero)

### Capítulo 1. Introducción a la programación y al pensamiento computacional
1.1 ¿Qué es programar y por qué le importa a un ingeniero?
1.2 Pensamiento computacional: descomposición, abstracción, reconocimiento de patrones, algoritmos
1.3 De la idea al código: el ciclo problema → algoritmo → programa → verificación
1.4 Pseudocódigo y diagramas de flujo como herramientas de diseño
1.5 Breve historia de Python y su papel en la ingeniería moderna
1.6 Aplicación de ingeniería: diseño de un algoritmo para el cálculo de caída de tensión en una línea de distribución (solo pseudocódigo, sin código aún)
1.7 Errores comunes / trampas — confundir algoritmo con programa, saltar directo al código sin diseño
1.8 Ejercicios propuestos (8)
1.9 Resumen del capítulo
1.10 Autoevaluación (quiz)

### Capítulo 2. Instalación y entorno de trabajo
2.1 Instalación de Python en Windows, Linux y macOS (referencia cruzada al Apéndice A)
2.2 Entornos virtuales y gestión de dependencias: `venv` vs. `conda`
2.3 El intérprete interactivo y el modo script
2.4 Editores y entornos: VS Code, Jupyter Notebook/Lab, terminal
2.5 Terminal básica de Linux/Windows: navegación, rutas, ejecución de scripts
2.6 Estructura mínima de un proyecto Python
2.7 Aplicación de ingeniería: preparar un entorno `conda` reproducible para un proyecto de análisis de datos experimentales
2.8 Errores comunes / trampas — mezclar `pip` y `conda`, rutas relativas mal resueltas, versión de Python incorrecta
2.9 Ejercicios propuestos (8)
2.10 Resumen del capítulo
2.11 Autoevaluación (quiz)

### Capítulo 3. Tipos de datos, variables y operadores
3.1 Variables: asignación, nombres, convenciones (PEP 8)
3.2 Tipos primitivos: `int`, `float`, `str`, `bool`, `complex`
3.3 Conversión de tipos (*casting*) y precisión numérica en ingeniería
3.4 Operadores aritméticos, de comparación, lógicos y de asignación aumentada
3.5 Precedencia de operadores
3.6 Aplicación de ingeniería: cálculo de esfuerzo, deformación y factor de seguridad en una barra sometida a tensión
3.7 Errores comunes / trampas — división entera vs. flotante, comparación de flotantes con `==`, errores de redondeo
3.8 Ejercicios propuestos (8)
3.9 Resumen del capítulo
3.10 Autoevaluación (quiz)

### Capítulo 4. Entrada/salida y formateo de texto
4.1 `input()` y conversión de entradas de usuario
4.2 `print()`: separadores, terminadores, múltiples argumentos
4.3 *f-strings*, `.format()` y formato con especificadores (precisión, notación científica, alineación)
4.4 Buenas prácticas de presentación de resultados numéricos de ingeniería
4.5 Aplicación de ingeniería: programa de captura y reporte formateado de mediciones de un sensor de temperatura
4.6 Errores comunes / trampas — mezclar tipos en `input()`, formato inconsistente de unidades
4.7 Ejercicios propuestos (8)
4.8 Resumen del capítulo
4.9 Autoevaluación (quiz)

### Capítulo 5. Estructuras de control: condicionales
5.1 `if`, `elif`, `else`
5.2 Operadores lógicos compuestos y tablas de verdad
5.3 Condicionales anidados vs. encadenados
5.4 Expresión condicional (operador ternario)
5.5 Aplicación de ingeniería: clasificación de un material según su esfuerzo de fluencia; lógica de disparo de una protección eléctrica por sobrecorriente
5.6 Errores comunes / trampas — indentación inconsistente, condiciones redundantes, comparar con `is` en vez de `==`
5.7 Ejercicios propuestos (8)
5.8 Resumen del capítulo
5.9 Autoevaluación (quiz)

### Capítulo 6. Estructuras de control: ciclos
6.1 `while`: condición de paro y riesgo de ciclos infinitos
6.2 `for` y la función `range()`
6.3 `break`, `continue`, `else` en ciclos
6.4 Ciclos anidados
6.5 Selección entre `for` y `while` según el problema de ingeniería
6.6 Aplicación de ingeniería: iteración de Newton-Raphson para raíces de una ecuación no lineal; barrido de frecuencia en un circuito RLC
6.7 Errores comunes / trampas — condición de paro mal definida, modificar la variable de control dentro del ciclo, complejidad innecesaria
6.8 Ejercicios propuestos (8)
6.9 Resumen del capítulo
6.10 Autoevaluación (quiz)

### Capítulo 7. Estructuras de datos nativas
7.1 Listas: creación, indexación, *slicing*, métodos, mutabilidad
7.2 Tuplas: inmutabilidad y sus usos en ingeniería (coordenadas, pares de valores)
7.3 Diccionarios: pares clave-valor, métodos, casos de uso (registros de sensores, configuración de sistemas)
7.4 Conjuntos: operaciones de unión, intersección, diferencia
7.5 Comprensión de listas, diccionarios y conjuntos
7.6 Elección de la estructura correcta según el problema
7.7 Aplicación de ingeniería: procesamiento de una serie de mediciones de vibración almacenadas en listas; catálogo de componentes eléctricos en un diccionario
7.8 Errores comunes / trampas — copia superficial vs. profunda, mutar una lista mientras se itera, confundir tupla con lista
7.9 Ejercicios propuestos (8)
7.10 Resumen del capítulo
7.11 Autoevaluación (quiz)

### Capítulo 8. Funciones
8.1 Definición, parámetros, valores de retorno
8.2 Argumentos posicionales, con nombre, por defecto, `*args`, `**kwargs`
8.3 Ámbito (*scope*): local, global, `nonlocal`
8.4 Funciones como objetos de primera clase
8.5 Documentación de funciones (*docstrings*)
8.6 Recursividad: caso base, caso recursivo, pila de llamadas
8.7 Aplicación de ingeniería: función para calcular el equivalente Thévenin de un circuito; cálculo recursivo de factorial de combinaciones en un problema de confiabilidad
8.8 Errores comunes / trampas — argumentos mutables por defecto, recursión sin caso base, efectos colaterales inesperados por variables globales
8.9 Ejercicios propuestos (8)
8.10 Resumen del capítulo
8.11 Autoevaluación (quiz)

### Capítulo 9. Manejo de errores y excepciones
9.1 Tipos de errores: sintaxis, tiempo de ejecución, lógicos
9.2 `try`, `except`, `else`, `finally`
9.3 Excepciones específicas vs. captura genérica
9.4 Lanzar excepciones propias (`raise`)
9.5 Definición de excepciones personalizadas
9.6 Validación defensiva en fronteras del sistema (entrada de usuario, archivos externos)
9.7 Aplicación de ingeniería: manejo robusto de errores al leer datos de un sensor con lecturas corruptas o fuera de rango físico
9.8 Errores comunes / trampas — capturar `Exception` genérica y ocultar el error real, no liberar recursos, excesivo manejo de errores donde no aplica
9.9 Ejercicios propuestos (8)
9.10 Resumen del capítulo
9.11 Autoevaluación (quiz)

### Capítulo 10. Módulos, paquetes y organización de proyectos
10.1 Importación de módulos: `import`, `from ... import`, alias
10.2 Módulos de la biblioteca estándar relevantes para ingeniería (`math`, `statistics`, `datetime`, `os`, `sys`)
10.3 Creación de módulos propios
10.4 Paquetes: `__init__.py`, estructura de carpetas
10.5 El espacio de nombres `if __name__ == "__main__"`
10.6 Organización recomendada de un proyecto de ingeniería en Python
10.7 Aplicación de ingeniería: reorganizar un script monolítico de análisis de señales en módulos separados (adquisición, procesamiento, reporte)
10.8 Errores comunes / trampas — importaciones circulares, contaminar el espacio de nombres con `from modulo import *`
10.9 Ejercicios propuestos (8)
10.10 Resumen del capítulo
10.11 Autoevaluación (quiz)

---

## PARTE II — HERRAMIENTAS CIENTÍFICAS PARA INGENIERÍA

### Capítulo 11. NumPy: arreglos, álgebra lineal básica, vectorización
11.1 El arreglo `ndarray`: creación, forma, tipo de dato
11.2 Indexación, *slicing* y *broadcasting*
11.3 Operaciones vectorizadas vs. ciclos explícitos (comparación de desempeño)
11.4 Álgebra lineal con `numpy.linalg`: sistemas de ecuaciones, determinantes, eigenvalores
11.5 Funciones matemáticas y estadísticas vectorizadas
11.6 Aplicación de ingeniería: solución de un sistema de ecuaciones de mallas en un circuito eléctrico mediante matrices; análisis modal simplificado de una estructura
11.7 Errores comunes / trampas — confundir multiplicación elemento a elemento con producto matricial, *broadcasting* no intencional
11.8 Ejercicios propuestos (8)
11.9 Resumen del capítulo
11.10 Autoevaluación (quiz)

### Capítulo 12. Matplotlib: visualización de datos y resultados de ingeniería
12.1 Anatomía de una figura: `Figure`, `Axes`, ejes, leyendas
12.2 Gráficas de líneas, dispersión, barras e histogramas
12.3 Subgráficas y paneles comparativos
12.4 Personalización: etiquetas, unidades, escalas logarítmicas, anotaciones
12.5 Exportación de figuras para reportes técnicos
12.6 Aplicación de ingeniería: curva de carga de un sistema eléctrico; diagrama esfuerzo-deformación de un ensayo de tensión
12.7 Errores comunes / trampas — ejes sin unidades, escalas engañosas, sobrecarga visual
12.8 Ejercicios propuestos (8)
12.9 Resumen del capítulo
12.10 Autoevaluación (quiz)

### Capítulo 13. Pandas: manejo de datos tabulares
13.1 Estructuras `Series` y `DataFrame`
13.2 Selección, filtrado e indexación (`loc`, `iloc`)
13.3 Limpieza de datos: valores faltantes, duplicados, tipos
13.4 Agrupamiento (`groupby`) y agregación
13.5 Series de tiempo: índices temporales, remuestreo
13.6 Aplicación de ingeniería: análisis de un histórico de mediciones de una planta industrial; consolidación de datos experimentales de múltiples ensayos
13.7 Errores comunes / trampas — encadenamiento de asignaciones (`SettingWithCopyWarning`), comparación ingenua de fechas
13.8 Ejercicios propuestos (8)
13.9 Resumen del capítulo
13.10 Autoevaluación (quiz)

### Capítulo 14. Lectura/escritura de archivos
14.1 Archivos de texto plano: apertura, lectura, escritura, gestores de contexto (`with`)
14.2 CSV: `csv` estándar vs. `pandas.read_csv`/`to_csv`
14.3 Excel: lectura y escritura con `pandas`/`openpyxl`
14.4 JSON: serialización y deserialización de estructuras de datos
14.5 Buenas prácticas de rutas de archivo (`pathlib`)
14.6 Aplicación de ingeniería: pipeline de lectura de datos crudos de un adquisidor de datos (formato CSV) y exportación de resultados procesados a Excel para un reporte técnico
14.7 Errores comunes / trampas — rutas absolutas no portables, codificación de caracteres, no cerrar archivos
14.8 Ejercicios propuestos (8)
14.9 Resumen del capítulo
14.10 Autoevaluación (quiz)

### Capítulo 15. Introducción a SciPy
15.1 Interpolación (`scipy.interpolate`)
15.2 Integración numérica (`scipy.integrate`)
15.3 Solución de ecuaciones no lineales (`scipy.optimize.root`, `fsolve`)
15.4 Optimización básica (`scipy.optimize.minimize`)
15.5 Aplicación de ingeniería: interpolación de una curva de eficiencia de una turbina; solución numérica de un punto de operación no lineal en un circuito con diodo
15.6 Errores comunes / trampas — mala elección del punto inicial en solvers iterativos, extrapolación fuera del dominio de interpolación
15.7 Ejercicios propuestos (8)
15.8 Resumen del capítulo
15.9 Autoevaluación (quiz)

---

## PARTE III — PROGRAMACIÓN ORIENTADA A OBJETOS DESDE CERO

### Capítulo 16. Motivación de la POO: de funciones a objetos
16.1 Límites del enfoque procedural en sistemas de ingeniería complejos
16.2 Abstracción de entidades del mundo real: componente, sistema, estado
16.3 Vocabulario de la POO: clase, objeto, instancia, atributo, método
16.4 Aplicación de ingeniería: reformular un simulador procedural de un circuito RC como problema orientado a objetos (solo diseño conceptual)
16.5 Errores comunes / trampas — usar clases donde una función basta, sobre-diseñar antes de entender el problema
16.6 Ejercicios propuestos (8)
16.7 Resumen del capítulo
16.8 Autoevaluación (quiz)

### Capítulo 17. Clases y objetos: atributos y métodos
17.1 Definición de una clase (`class`)
17.2 Atributos de instancia vs. atributos de clase
17.3 Métodos de instancia
17.4 Instanciación y ciclo de vida básico de un objeto
17.5 Aplicación de ingeniería: clase `Resistor` con atributos de resistencia, tolerancia y método de cálculo de disipación de potencia
17.6 Errores comunes / trampas — confundir atributo de clase con atributo de instancia (mutabilidad compartida no deseada)
17.7 Ejercicios propuestos (8)
17.8 Resumen del capítulo
17.9 Autoevaluación (quiz)

### Capítulo 18. Constructores, `self` y el ciclo de vida de un objeto
18.1 `__init__` y la inicialización del estado
18.2 El significado de `self` y el enlace método-instancia
18.3 `__new__` (mención breve) y `__del__`
18.4 Validación de datos en el constructor
18.5 Aplicación de ingeniería: clase `Viga` que valida en el constructor que la longitud y el módulo de elasticidad sean físicamente válidos
18.6 Errores comunes / trampas — olvidar `self` en la definición de métodos, lógica pesada en `__init__`
18.7 Ejercicios propuestos (8)
18.8 Resumen del capítulo
18.9 Autoevaluación (quiz)

### Capítulo 19. Encapsulamiento y control de acceso
19.1 Convenciones de Python: público, `_protegido`, `__privado` (*name mangling*)
19.2 *Properties* (`@property`, *setters*, *getters*)
19.3 Validación de invariantes mediante *properties*
19.4 Diseño de interfaces limpias para una clase
19.5 Aplicación de ingeniería: clase `Bateria` que encapsula el estado de carga y evita asignaciones fuera de rango físico (0–100 %)
19.6 Errores comunes / trampas — exponer atributos mutables sin control, abusar de *getters/setters* triviales sin valor agregado
19.7 Ejercicios propuestos (8)
19.8 Resumen del capítulo
19.9 Autoevaluación (quiz)

### Capítulo 20. Herencia simple y múltiple
20.1 Sintaxis de herencia, `super()`
20.2 Jerarquías de clases y el principio de sustitución
20.3 Herencia múltiple y el orden de resolución de métodos (MRO)
20.4 Cuándo usar herencia y cuándo evitarla
20.5 Aplicación de ingeniería: jerarquía `Maquina` → `MaquinaElectrica` → `MotorInduccion`
20.6 Errores comunes / trampas — jerarquías profundas innecesarias, herencia múltiple ambigua, romper el principio de sustitución de Liskov
20.7 Ejercicios propuestos (8)
20.8 Resumen del capítulo
20.9 Autoevaluación (quiz)

### Capítulo 21. Polimorfismo y sobrescritura de métodos
21.1 Polimorfismo por herencia vs. *duck typing*
21.2 Sobrescritura (`override`) de métodos
21.3 `isinstance()`, `issubclass()` y su uso apropiado
21.4 Aplicación de ingeniería: método `calcular_potencia()` polimórfico en distintos tipos de generador (eólico, solar, térmico)
21.5 Errores comunes / trampas — verificaciones de tipo excesivas que contradicen el polimorfismo
21.6 Ejercicios propuestos (8)
21.7 Resumen del capítulo
21.8 Autoevaluación (quiz)

### Capítulo 22. Métodos especiales
22.1 `__init__`, `__str__`, `__repr__`
22.2 `__eq__`, `__lt__`, `__hash__` y comparabilidad de objetos
22.3 Sobrecarga de operadores aritméticos (`__add__`, `__mul__`, etc.)
22.4 `__len__`, `__getitem__`, `__iter__` (adelanto de iteradores)
22.5 Aplicación de ingeniería: clase `Vector2D` o `Fasor` con operadores aritméticos sobrecargados para análisis de circuitos en CA
22.6 Errores comunes / trampas — `__eq__` sin `__hash__` consistente, `__repr__` no reproducible
22.7 Ejercicios propuestos (8)
22.8 Resumen del capítulo
22.9 Autoevaluación (quiz)

### Capítulo 23. Clases abstractas e interfaces (`abc`)
23.1 El módulo `abc` y `ABCMeta`
23.2 Métodos abstractos (`@abstractmethod`)
23.3 Diseño de contratos mediante interfaces
23.4 Aplicación de ingeniería: interfaz abstracta `Sensor` con implementaciones concretas (`SensorTemperatura`, `SensorPresion`)
23.5 Errores comunes / trampas — instanciar una clase abstracta, interfaces demasiado amplias
23.6 Ejercicios propuestos (8)
23.7 Resumen del capítulo
23.8 Autoevaluación (quiz)

### Capítulo 24. Composición vs. herencia; principios SOLID
24.1 Composición: "tiene un" vs. herencia: "es un"
24.2 Principios SOLID explicados con ejemplos de ingeniería
24.3 Cuándo preferir composición
24.4 Aplicación de ingeniería: rediseñar un sistema de control (`SistemaControl` compuesto por `Sensor`, `Controlador`, `Actuador`) aplicando SOLID
24.5 Errores comunes / trampas — herencia forzada para reutilizar código, violación del principio de responsabilidad única
24.6 Ejercicios propuestos (8)
24.7 Resumen del capítulo
24.8 Autoevaluación (quiz)

---

## PARTE IV — POO AVANZADA Y BUENAS PRÁCTICAS DE INGENIERÍA DE SOFTWARE

### Capítulo 25. Decoradores y funciones de orden superior
25.1 Funciones como argumentos y valores de retorno
25.2 Sintaxis de decoradores (`@decorador`)
25.3 Decoradores con argumentos
25.4 Decoradores útiles en ingeniería: medición de tiempo de ejecución, *caching* de resultados costosos
25.5 Aplicación de ingeniería: decorador para registrar (*log*) el tiempo de cómputo de una simulación numérica
25.6 Errores comunes / trampas — perder metadatos de la función decorada (uso de `functools.wraps`)
25.7 Ejercicios propuestos (8)
25.8 Resumen del capítulo
25.9 Autoevaluación (quiz)

### Capítulo 26. Generadores, iteradores y expresiones *lazy*
26.1 El protocolo de iteración (`__iter__`, `__next__`)
26.2 Generadores con `yield`
26.3 Expresiones generadoras vs. comprensión de listas
26.4 Evaluación perezosa y eficiencia de memoria
26.5 Aplicación de ingeniería: generador de una secuencia de mediciones simuladas de un sensor sin cargar todo el flujo de datos en memoria
26.6 Errores comunes / trampas — agotar un generador y reutilizarlo, confundir generador con lista
26.7 Ejercicios propuestos (8)
26.8 Resumen del capítulo
26.9 Autoevaluación (quiz)

### Capítulo 27. Manejadores de contexto
27.1 La sentencia `with`
27.2 Protocolo `__enter__`/`__exit__`
27.3 `contextlib` y `@contextmanager`
27.4 Aplicación de ingeniería: manejador de contexto para abrir y cerrar de forma segura una conexión a un puerto serie de adquisición de datos
27.5 Errores comunes / trampas — no liberar recursos ante una excepción dentro del bloque `with`
27.6 Ejercicios propuestos (8)
27.7 Resumen del capítulo
27.8 Autoevaluación (quiz)

### Capítulo 28. `dataclasses` y tipado estático
28.1 `@dataclass`: reducción de código repetitivo
28.2 Comparación con clases tradicionales
28.3 Anotaciones de tipo (`typing`): `List`, `Dict`, `Optional`, `Union`
28.4 Verificación estática con `mypy` (introducción)
28.5 Aplicación de ingeniería: `dataclass` para representar el estado de un nodo en una red eléctrica (voltaje, ángulo, potencia inyectada)
28.6 Errores comunes / trampas — mutabilidad por defecto en campos de `dataclass`, tipado decorativo sin verificación real
28.7 Ejercicios propuestos (8)
28.8 Resumen del capítulo
28.9 Autoevaluación (quiz)

### Capítulo 29. Patrones de diseño esenciales para ingeniería
29.1 *Factory*: creación desacoplada de objetos (ej. fábrica de tipos de generadores eléctricos)
29.2 *Strategy*: intercambio de algoritmos (ej. distintos métodos de integración numérica)
29.3 *Observer*: notificación de eventos (ej. sistema de alarmas ante lecturas fuera de rango)
29.4 *Singleton*: gestión de una única instancia de configuración global
29.5 Aplicación de ingeniería: sistema de monitoreo con patrón *Observer* que notifica a múltiples suscriptores ante una falla detectada
29.6 Errores comunes / trampas — aplicar un patrón donde no resuelve un problema real, *Singleton* como antipatrón cuando se abusa de él
29.7 Ejercicios propuestos (8)
29.8 Resumen del capítulo
29.9 Autoevaluación (quiz)

### Capítulo 30. Pruebas unitarias y depuración sistemática
30.1 ¿Por qué probar código de ingeniería? Confiabilidad de resultados numéricos
30.2 `unittest`: estructura de casos de prueba
30.3 `pytest`: sintaxis simplificada, *fixtures*, parametrización
30.4 Depuración sistemática: lectura de *tracebacks*, uso de `pdb`/depurador de VS Code
30.5 Aplicación de ingeniería: suite de pruebas para verificar la clase `Viga` del Capítulo 18 y funciones de cálculo estructural
30.6 Errores comunes / trampas — pruebas que no aíslan la unidad bajo prueba, ausencia de casos límite
30.7 Ejercicios propuestos (8)
30.8 Resumen del capítulo
30.9 Autoevaluación (quiz)

### Capítulo 31. Empaquetado, control de versiones y reproducibilidad
31.1 Estructura de un paquete distribuible (`pyproject.toml`)
31.2 Control de versiones con Git: `init`, `add`, `commit`, `branch`, `.gitignore`
31.3 Entornos reproducibles: `requirements.txt`, `environment.yml` (conda)
31.4 Documentación mínima de un proyecto (`README`)
31.5 Aplicación de ingeniería: empaquetar el simulador desarrollado a lo largo del libro como un módulo instalable e inicializar su repositorio Git
31.6 Errores comunes / trampas — versionar entornos virtuales completos, mensajes de commit no descriptivos
31.7 Ejercicios propuestos (8)
31.8 Resumen del capítulo
31.9 Autoevaluación (quiz)

### Capítulo 32. Introducción a la concurrencia
32.1 Procesos vs. hilos: modelo mental y el GIL de Python
32.2 `threading`: cuándo conviene (E/S intensiva)
32.3 `multiprocessing`: cuándo conviene (cómputo intensivo)
32.4 Condiciones de carrera y mecanismos básicos de sincronización
32.5 Aplicación de ingeniería: paralelizar una simulación de Monte Carlo para el análisis de confiabilidad de un sistema eléctrico
32.6 Errores comunes / trampas — paralelizar tareas ligadas a CPU con `threading` sin beneficio real, condiciones de carrera no detectadas
32.7 Ejercicios propuestos (8)
32.8 Resumen del capítulo
32.9 Autoevaluación (quiz)

---

## PARTE V — PROYECTO INTEGRADOR

### Capítulo 33. Estudio de caso integral
33.1 Definición del problema: simulador orientado a objetos de un sistema de ingeniería completo
33.2 Opción propuesta por defecto: simulador de una red eléctrica de distribución simplificada (nodos, líneas, cargas, generadores) — alineable con las líneas de investigación del autor (MOPSO, optimización energética) como extensión opcional
33.3 Diseño de la arquitectura de clases (diagrama UML con TikZ)
33.4 Implementación incremental integrando: herencia, polimorfismo, encapsulamiento, `dataclasses`, patrones de diseño, pruebas unitarias
33.5 Persistencia de resultados (CSV/JSON) y visualización (Matplotlib)
33.6 Extensión propuesta para el lector: variante orientada a optimización (integración con `scipy.optimize` o un algoritmo evolutivo simple)
33.7 Discusión final: de este proyecto a un sistema de software de ingeniería real
33.8 Ejercicios propuestos de extensión (8)
33.9 Resumen del capítulo

---

## APÉNDICES

### Apéndice A. Instalación detallada y gestión de entornos
A.1 Windows, A.2 Linux (Ubuntu), A.3 macOS, A.4 `venv` paso a paso, A.5 `conda` paso a paso, A.6 Resolución de problemas comunes de instalación

### Apéndice B. Referencia rápida de sintaxis (*cheat sheet*)
Tablas condensadas: tipos de datos, operadores, estructuras de control, estructuras de datos, sintaxis de clases, métodos especiales, módulos estándar más usados

### Apéndice C. Soluciones completas a los ejercicios
Organizado por capítulo (C.1 a C.33), con código verificado y explicación de la solución

### Apéndice D. Glosario de términos técnicos (inglés-español)
Términos clave de cada parte del libro con definición breve y equivalente en español

### Apéndice E. Bibliografía y recursos adicionales
Libros de referencia, documentación oficial, recursos complementarios por tema (Python científico, POO, patrones de diseño, ingeniería de software)

---

## Notas sobre esta propuesta

- Se respetó estrictamente la progresión de cero a avanzado: ningún concepto de POO aparece antes de la Parte III.
- Se añadió el Capítulo 2 (entorno) inmediatamente después del Capítulo 1 conceptual, antes de tocar sintaxis, para que el estudiante tenga Python funcionando antes del Capítulo 3.
- En el Capítulo 33 se propone por defecto un simulador de red eléctrica de distribución como hilo conductor, dado el perfil de investigación del autor; puede sustituirse por un sistema mecánico, de control o industrial si se prefiere mayor neutralidad disciplinaria para un curso con estudiantes de todas las ingenierías.
- Cada capítulo mantiene la estructura de 8 secciones pedagógicas exigida (motivación, teoría, ejemplos, aplicación, errores comunes, ejercicios, resumen, autoevaluación), salvo el Capítulo 33 (proyecto integrador), que sustituye el quiz por ejercicios de extensión dado su carácter acumulativo.

**Pendiente de tu aprobación antes de iniciar la redacción de contenido (Capítulo 1 o el que indiques como muestra) y del andamiaje del repositorio (`main.tex`, `preambulo.tex`, `capitulos/`, `codigo/`, etc.).**
