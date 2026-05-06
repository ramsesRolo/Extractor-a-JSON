# Extractor de Correos a JSON (PoC IA Generativa)

Prueba de Concepto (PoC) desarrollada en **Python** para demostrar la aplicación de **Inteligencia Artificial Generativa** en procesos administrativos y atención al cliente.

Esta aplicación permite transformar correos electrónicos desordenados o escritos en lenguaje natural en **datos estructurados en formato JSON**, listos para integrarse en CRMs, ERPs, bases de datos o flujos de automatización empresarial.

Utiliza modelos generativos para interpretar el contenido del mensaje, identificar información relevante y clasificar automáticamente cada solicitud.

---

## Tecnologías y Herramientas utilizadas

**Lenguaje:** Python  

**Framework IA:** LangChain (Arquitectura moderna con LCEL - LangChain Expression Language)  

**Modelo Generativo:** Google Gemini 2.5 Flash  

**Validación y Estructuración:** Pydantic  

**Interfaz de Usuario:** Streamlit  

---

## Flujo de la Aplicación

### Extracción
Recepción del correo del cliente en texto libre desde la interfaz web.

### Interpretación
El modelo Gemini analiza el mensaje y comprende intención, contexto y datos relevantes.

### Estructuración
Se utiliza un esquema Pydantic que obliga a la IA a devolver una respuesta limpia y consistente en formato JSON.

### Clasificación
La aplicación categoriza automáticamente el correo en:

- Queja  
- Presupuesto  
- Duda técnica  
- Otro  

### Priorización
Se detecta el nivel de urgencia según el tono del mensaje:

- Alta  
- Media  
- Baja  

### Resultado
Visualización inmediata del JSON listo para uso empresarial.

---

## Datos que Extrae

- Nombre del cliente  
- DNI / NIE / Documento identificativo  
- Número de pedido o factura  
- Categoría del correo  
- Nivel de urgencia  

---

## Cómo ejecutar el proyecto en local

1. Clona este repositorio.  

2. Instala las dependencias:

```bash id="o0a1wz"
pip install -r requirements.txt
