import streamlit as st
import random
from datetime import datetime

# Configuración de la página
st.set_page_config(
    page_title="Mi Hola Mundo",
    page_icon="🌍",
    layout="centered"
)

# Estilo CSS personalizado
st.markdown("""
    <style>
    .main-title {
        font-size: 4rem;
        font-weight: bold;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
        animation: fadeIn 1.5s ease-in;
    }
    
    .subtitle {
        text-align: center;
        color: #666;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        text-align: center;
        color: white;
        margin: 2rem 0;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    
    .button-style {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border: none;
        color: white;
        padding: 10px 20px;
        border-radius: 10px;
        font-size: 1rem;
        cursor: pointer;
        transition: transform 0.3s ease;
    }
    
    .button-style:hover {
        transform: scale(1.05);
    }
    </style>
""", unsafe_allow_html=True)

# Título principal con animación
st.markdown('<div class="main-title">✨ ¡Hola Mundo! 🌍</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Bienvenido a mi aplicación con Streamlit</div>', unsafe_allow_html=True)

# Columna para organizar el contenido
col1, col2, col3 = st.columns([1,2,1])

with col2:
    # Card con mensaje personalizado
    st.markdown("""
        <div class="card">
            <h2>🎉 Streamlit es increíble 🎉</h2>
            <p>Construye aplicaciones web con Python de manera rápida y sencilla</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Input del usuario
    nombre = st.text_input("✏️ ¿Cómo te llamas?", placeholder="Escribe tu nombre aquí...")
    
    if nombre:
        st.balloons()
        st.success(f"🌸 ¡Bienvenido/a {nombre}! Disfruta tu experiencia con Streamlit 🌸")
    
    # Botón interactivo
    if st.button("🎨 Haz clic para un mensaje especial", use_container_width=True):
        mensajes = [
            "✨ Streamlit hace que el desarrollo web sea divertido!",
            "🚀 Puedes crear dashboards increíbles con pocas líneas de código",
            "💡 La simplicidad de Python combinada con la potencia de la web",
            "🎯 ¡Tú también puedes crear aplicaciones asombrosas!",
            "🌟 El cielo es el límite con Streamlit"
        ]
        st.info(random.choice(mensajes))
    
    # Mostrar hora actual
    st.markdown("---")
    hora_actual = datetime.now().strftime("%H:%M:%S")
    st.caption(f"🕒 Hora actual: {hora_actual}")

# Sidebar con información
with st.sidebar:
    st.markdown("## 🎯 Acerca de")
    st.markdown("""
    ### Características:
    - ✅ Interfaz moderna
    - ✅ Animaciones CSS
    - ✅ Interactividad
    - ✅ Diseño responsive
    
    ### Tecnologías:
    - Python 🐍
    - Streamlit 🌊
    - CSS 🎨
    """)
    
    # Selector de tema de colores
    tema = st.selectbox(
        "🎨 Elige un tema de color",
        ["Morado", "Azul", "Verde", "Rojo"]
    )
    
    if tema == "Azul":
        st.markdown("""
            <style>
            .card {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            }
            </style>
        """, unsafe_allow_html=True)
    
    # Contador de visitas
    if 'contador' not in st.session_state:
        st.session_state.contador = 0
    
    if st.button("👆 Presiona para contar"):
        st.session_state.contador += 1
    
    st.metric("Visitas", st.session_state.contador)

# Footer
st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #666; padding: 1rem;">
        <p>Hecho con ❤️ usando Streamlit | 🚀 Versión 1.0</p>
    </div>
""", unsafe_allow_html=True)