import streamlit as st
import os
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

# 1. Configuración de la página web
st.set_page_config(page_title="Extractor a JSON", layout="centered")
st.title(" Extractor de Correos a JSON")
st.write("Convierte correos caóticos de clientes en datos estructurados listos para bases de datos.")

# Pide la API Key en la barra lateral
api_key = st.sidebar.text_input("Introduce tu Google Gemini API Key:", type="password")

# 2. DEFINIMOS EL MOLDE (Pydantic)
# Aquí le decimos a la IA exactamente qué datos queremos y qué significan
class DatosTicket(BaseModel):
    nombre_cliente: str = Field(description="Nombre y apellidos del cliente. Si no aparece, pon 'Desconocido'.")
    dni: str = Field(description="DNI, NIE o documento de identidad del cliente.")
    numero_pedido: str = Field(description="Número del pedido o factura. Si no hay, pon 'No aplicable'.")
    categoria: str = Field(description="Clasifica el correo en una de estas opciones: 'Queja', 'Presupuesto', 'Duda técnica', 'Otro'.")
    urgencia: str = Field(description="Nivel de urgencia deducido del tono del mensaje: 'Alta', 'Media', 'Baja'.")

if api_key:
    os.environ["GOOGLE_API_KEY"] = api_key
    
    # 3. Interfaz: El correo caótico de entrada
    correo_cliente = st.text_area(
        "Pega aquí el correo del cliente:", 
        height=200, 
        placeholder="Ej: Hola, soy María López con DNI 12345678Z. ¡Estoy súper enfadada! Mi pedido 9982X no ha llegado y lo necesito para mañana..."
    )
    
    if st.button("Extraer Datos a JSON"):
        if correo_cliente:
            with st.spinner("Procesando correo con Gemini..."):
                # 4. Configurar el LLM
                # Usamos temperature=0 porque no queremos creatividad, queremos precisión absoluta
                llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
                
                # Le atamos el "molde" de Pydantic al modelo
                structured_llm = llm.with_structured_output(DatosTicket)
                
                # 5. El Prompt
                prompt_template = """
                Eres un asistente administrativo corporativo experto. 
                Lee el siguiente correo electrónico de un cliente y extrae la información solicitada.
                
                Correo del cliente:
                {correo}
                """
                prompt = PromptTemplate.from_template(prompt_template)
                
                # 6. Crear y ejecutar la Cadena (LCEL)
                extraccion_chain = prompt | structured_llm
                
                resultado = extraccion_chain.invoke({"correo": correo_cliente})
                
                # 7. Mostrar el resultado por pantalla
                st.success("¡Datos extraídos con éxito!")
                
                # Streamlit mostrará el objeto de Pydantic como un JSON perfecto
                st.json(resultado.model_dump())
        else:
            st.warning("Por favor, introduce un correo primero.")
else:
    st.warning("Por favor, introduce tu API Key en el menú lateral para empezar.")