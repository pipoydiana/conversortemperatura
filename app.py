import streamlit as st

def convert_temperature(value, from_unit, to_unit):
    """
    Realiza la conversión de temperatura entre C, F y K.
    """
    # Primero convertimos la entrada a Celsius como base
    if from_unit == "Celsius":
        temp_c = value
    elif from_unit == "Fahrenheit":
        temp_c = (value - 32) * 5/9
    elif from_unit == "Kelvin":
        temp_c = value - 273.15
    
    # Luego convertimos de Celsius a la unidad de destino
    if to_unit == "Celsius":
        return temp_c
    elif to_unit == "Fahrenheit":
        return (temp_c * 9/5) + 32
    elif to_unit == "Kelvin":
        return temp_c + 273.15

# Configuración de la página
st.set_page_config(page_title="Conversor de Temperatura", page_icon="🌡️")

def main():
    st.title("🌡️ Conversor de Temperatura Pro")
    st.markdown("""
    Esta aplicación permite convertir valores entre las escalas **Celsius**, **Fahrenheit** y **Kelvin** de forma instantánea.
    """)

    # Crear columnas para una mejor distribución visual
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Entrada")
        value = st.number_input("Introduce el valor:", value=0.0, step=0.1, format="%.2f")
        from_unit = st.selectbox("De:", ["Celsius", "Fahrenheit", "Kelvin"])

    with col2:
        st.subheader("Salida")
        to_unit = st.selectbox("A:", ["Celsius", "Fahrenheit", "Kelvin"], index=1)
        
    # Realizar conversión
    result = convert_temperature(value, from_unit, to_unit)

    # Mostrar resultado con estilo
    st.divider()
    
    # Colores según la unidad
    unit_symbols = {"Celsius": "°C", "Fahrenheit": "°F", "Kelvin": "K"}
    
    st.metric(
        label=f"Resultado en {to_unit}",
        value=f"{result:.2f} {unit_symbols[to_unit]}",
        delta=f"{value} {unit_symbols[from_unit]}",
        delta_color="off"
    )

    # Información adicional (Fórmulas)
    with st.expander("Ver fórmulas de conversión"):
        st.write("**Celsius a Fahrenheit:** `(°C * 9/5) + 32`")
        st.write("**Celsius a Kelvin:** `°C + 273.15`")
        st.write("**Fahrenheit a Celsius:** `(°F - 32) * 5/9`")
        st.write("**Kelvin a Celsius:** `K - 273.15`")

if __name__ == "__main__":
    main()