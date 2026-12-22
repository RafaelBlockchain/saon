# saon
SAON es el "Sistema Automático Operativo Notarial". Plataforma Inteligente de Gestión, Estructuración y generación de escrituras públicas, basado en casos jurídicos estandarizados. Optimiza la productividad, reduce errores y preserva la función notarial mediante control humano, trazabilidad completa y aprendizaje continuo seguro. 
SAON — Descripción Técnica
¿Qué es SAON?
   
SAON es una plataforma de procesamiento documental jurídico-notarial asistido por IA y reglas estructuradas, diseñada para ingestar, interpretar, validar, anonimizar y transformar documentos notariales en información utilizable, verificable y operativamente accionable.

En términos técnicos, SAON fue creado para resolver un problema crítico del ecosistema notarial:

La dependencia de lectura manual, revisión visual y transcripción operativa de documentos complejos, heterogéneos y altamente sensibles.
Problema que SAON resuelve

Las notarías trabajan diariamente con grandes volúmenes de documentos como:

escrituras públicas
compraventas
poderes
sucesiones
protocolizaciones
documentos de familia
documentos societarios
soportes escaneados
PDFs híbridos
anexos de registro e identificación

Estos documentos presentan varios problemas estructurales:

1) Alta heterogeneidad documental

Los documentos pueden venir como:

PDF escaneado
PDF con texto embebido
imagen
TIFF
HEIC
documentos con múltiples páginas
documentos con distinta calidad visual

Esto hace que no exista una entrada homogénea para automatizar procesos de forma simple.

2) Alto costo operativo de lectura y extracción

Gran parte del trabajo notarial y pre-notarial depende de:

leer documentos completos
identificar comparecientes
detectar matrículas, áreas, valores, fechas, actos
revisar consistencia entre secciones
preparar minutas o borradores
validar integridad formal antes de protocolizar

Hoy, gran parte de eso todavía se hace de forma:

manual
repetitiva
propensa a error
dependiente de experiencia humana
3) Riesgo jurídico y operativo

Un error en interpretación documental puede impactar:

la calidad de la escritura
la consistencia de la información
la trazabilidad
la revisión interna
la relación con usuarios y entidades
el cumplimiento documental

En notarías, automatizar mal es peor que no automatizar.

Por eso SAON no fue diseñado como “un OCR bonito”, sino como un sistema con capas de control y trazabilidad.

¿Para qué fue creado SAON?

SAON fue creado para convertirse en un motor documental especializado para flujos notariales, capaz de transformar documentos jurídicos en una secuencia de objetos estructurados y auditables.

En términos funcionales, SAON fue creado para:

1) Estandarizar la entrada documental

SAON recibe documentos de distinta naturaleza y los normaliza en un formato consistente y procesable.

Esto permite:
desacoplar el origen del archivo del procesamiento posterior
garantizar trazabilidad por página
preparar el documento para OCR y análisis
2) Extraer texto útil desde soportes no estructurados

Mediante OCR y limpieza documental, SAON convierte imágenes o PDFs escaneados en texto utilizable, sin depender de que el archivo venga bien formado.

Esto permite:
leer soportes históricos
trabajar con escaneos notariales
procesar archivos operativos reales, no solo documentos “perfectos”
3) Identificar estructura jurídica dentro del documento

No basta con “leer texto”.

SAON fue creado para entender la forma jurídica del documento, separando bloques como:

encabezado
comparecientes
identificación
inmueble
linderos
tradición
cláusulas
firmas / cierre
Esto permite:
reducir ruido
preparar extracción de campos con contexto
construir interpretaciones más confiables
4) Convertir texto jurídico en datos estructurados

SAON transforma contenido documental en entidades operativas como:

comparecientes
cédulas
matrícula inmobiliaria
dirección
área
valor
número de escritura
notaría
fecha
acto jurídico
Esto permite:
validación automática
consultas internas
indexación
automatización posterior
generación de salidas útiles
5) Validar consistencia documental

SAON no fue creado solo para “extraer”, sino para evaluar si lo extraído es jurídicamente utilizable.

Esto incluye:
faltantes
formatos inválidos
inconsistencias internas
campos obligatorios ausentes
señales de revisión humana requerida
Esto es clave porque:

En entorno notarial, la confianza del dato importa tanto como el dato mismo.

6) Proteger información sensible

SAON incorpora una capa de anonimización para producir versiones seguras del contenido, útiles para:

QA
entrenamiento
pruebas
demostraciones
auditoría
revisión externa controlada

Esto es especialmente importante en notarías porque se trabaja con:

identidad
patrimonio
actos civiles
relaciones familiares
información altamente sensible
7) Generar salidas operativas reutilizables

Finalmente, SAON puede convertir la información procesada en salidas de alto valor como:

resúmenes jurídicos
reportes de validación
memorandos de revisión
borradores base de minuta
documentos de apoyo al flujo notarial

Es decir:

SAON no solo “lee documentos”; los convierte en trabajo útil para la notaría.
¿Por qué SAON fue creado específicamente para notarías?

Porque las notarías tienen una combinación muy particular de necesidades que no resuelven bien ni los OCR genéricos ni los sistemas documentales tradicionales.

1) Porque el trabajo notarial es documental por naturaleza

La notaría no opera sobre “tickets” o “formularios simples”.

Opera sobre:

actos jurídicos
documentos extensos
lenguaje formal
soportes heterogéneos
trazabilidad documental

Eso exige un sistema diseñado para documentos jurídicos complejos, no un parser genérico.

2) Porque la precisión contextual importa más que la extracción bruta

En una notaría no basta con detectar un número o un nombre.

Hay que saber:

qué representa ese número
si corresponde al compareciente correcto
si el inmueble está bien identificado
si el acto jurídico tiene sentido con el contenido
si el documento es apto para revisión o continuación de flujo

Eso exige una arquitectura con etapas como:

segmentación
estructuración
validación
drafting

Y no solo OCR.

3) Porque la automatización notarial necesita control, no caja negra

Muchos sistemas “inteligentes” fallan en notarías porque:

no explican lo que hicieron
no separan etapas
no permiten revisión
no generan trazabilidad suficiente

SAON fue creado con un diseño modular precisamente para evitar eso.

Cada etapa produce un artefacto claro:

documento normalizado
resultado OCR
segmentación
estructura
validación
anonimización
draft

Eso permite:

auditoría
debugging
mejora incremental
intervención humana controlada
4) Porque las notarías necesitan acelerar operación sin perder seguridad

El objetivo de SAON no es “reemplazar al notario”.

El objetivo es:

Reducir carga operativa repetitiva, aumentar consistencia documental y acelerar preparación/revisión, sin sacrificar control jurídico.

Eso es exactamente el tipo de automatización que sí tiene sentido en notarías.

Arquitectura funcional de SAON

SAON fue diseñado como un pipeline modular de 7 etapas:

1. Ingestion

Normaliza el documento de entrada y genera artefactos por página.

2. OCR

Extrae texto desde imágenes o PDFs escaneados.

3. Segmentation

Divide el documento en bloques jurídicamente relevantes.

4. Structuring

Extrae entidades y campos clave del documento.

5. Validation

Evalúa integridad, formato y consistencia documental.

6. Anonymization

Protege datos sensibles para usos seguros.

7. Drafting

Genera salidas documentales y operativas reutilizables.

¿Qué hace valioso a SAON frente a soluciones genéricas?

SAON no es simplemente:

un OCR
un parser de PDF
un chatbot legal
un generador de documentos

SAON es valioso porque integra en un solo flujo:

lectura + comprensión estructural + validación + producción documental

Eso es mucho más útil para notarías que cualquier herramienta aislada.

Beneficio técnico-operativo para notarías

Implementado correctamente, SAON puede ayudar a una notaría a:

reducir tiempos de lectura y preanálisis
disminuir errores de transcripción
detectar faltantes más temprano
mejorar consistencia entre documentos
preparar borradores con más rapidez
habilitar revisión humana más enfocada
construir trazabilidad documental más robusta
habilitar automatización futura sobre base confiable
Conclusión técnica
SAON fue creado como una capa de inteligencia documental especializada para el entorno notarial, con el propósito de convertir documentos jurídicos complejos en información estructurada, validada, protegida y reutilizable dentro de flujos reales de operación.

No busca sustituir criterio jurídico humano.

Busca algo mucho más útil y realista:

 Hacer que el trabajo documental notarial sea más rápido, más consistente, más trazable y más escalable.
