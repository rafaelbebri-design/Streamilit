import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="Dashboard SURA",
    page_icon="📊",
    layout="wide"
)

# CSS personalizado para centrar el iframe y establecer fondo blanco
st.markdown("""
    <style>
    /* Remover padding y margen por defecto */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 100%;
    }
    
    /* Estilo para centrar el contenido */
    .center-container {
        display: flex;
        justify-content: center;
        align-items: center;
        min-height: 80vh;
    }
    
    /* Asegurar que el fondo sea blanco */
    .stApp {
        background-color: white;
    }
    
    /* Ocultar elementos de Streamlit que no necesitas */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# Contenedor centrado con el iframe de Power BI
st.markdown("""
    <div class="center-container">
        <iframe 
            title="sura" 
            width="1200" 
            height="750" 
            src="https://app.powerbi.com/view?r=eyJrIjoiYWIyZDcxN2YtMGI5Mi00NWE1LWI3YjItNjNiZDJjMmIxOWJhIiwidCI6ImEyYmE0MzQ1LTc3NjQtNGQyMi1iNmExLTdjZjUyOGYzYjNhNSIsImMiOjR9" 
            frameborder="0" 
            allowFullScreen="true">
        </iframe>
    </div>
    """, unsafe_allow_html=True)
