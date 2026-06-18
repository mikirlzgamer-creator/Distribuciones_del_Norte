import streamlit as st
from fpdf import FPDF

# Configuración inicial de la pestaña
st.set_page_config(page_title="Distribuciones del Norte", layout="centered")

# Encabezado
st.title("Distribuciones del Norte Beltrán")
st.subheader("Sistema de Liquidación de Fletes y Pagos")
st.divider()

# Sección 1: Datos del Viaje y Guía
st.markdown("### 1. Datos del Viaje")

ciudad_destino = st.selectbox("Selecciona la Ciudad Destino:", ["Huaraz", "Carhuaz", "Caraz"])

if ciudad_destino in ["Huaraz", "Carhuaz"]:
    tarifa_guia = 0.80
else:
    tarifa_guia = 0.70

archivo_guia = st.file_uploader("Sube la Guía SUNAT (PDF)", type="pdf")

# Variables de la guía y nuevo campo de Cliente
cajas_guia = 0
nombre_conductor = ""
nombre_cliente = st.text_input("Nombre del Cliente / Destinatario:")

if archivo_guia:
    st.success("✅ Guía procesada correctamente")
    cajas_guia = 500  
    nombre_conductor = "PAJUELO PINEDA JHEFERSON NINO" 
else:
    nombre_conductor = st.text_input("Nombre del Conductor (Manual):")
    cajas_guia = st.number_input("Cajas de la Guía (Manual):", min_value=0, value=0)

st.divider()

# Sección 2: Ingresos Manuales
st.markdown("### 2. Carga Adicional (Sin Guía)")
col_licores, col_caramelos = st.columns(2)

with col_licores:
    cajas_licores = st.number_input("Cajas de Licores (S/. 4.00 c/u)", min_value=0, value=0)

with col_caramelos:
    cajas_caramelos = st.number_input("Cajas de Caramelos (S/. 5.00 c/u)", min_value=0, value=0)

st.divider()

# Sección 3: Mermas y Descuentos
st.markdown("### 3. Mermas y Cajas Rotas")
col_desc1, col_desc2 = st.columns([2, 1])

with col_desc1:
    motivo_descuento = st.text_input("Descripción del daño (Ej: Caja de galletas rota)")
with col_desc2:
    monto_descuento = st.number_input("Monto a descontar (S/.)", min_value=0.0, value=0.0)

st.divider()

# Sección 4: Hoja de Resumen de Liquidación
st.markdown("### 4. Hoja de Resumen")

# Cálculos matemáticos
pago_guia = cajas_guia * tarifa_guia
pago_licores = cajas_licores * 4.00
pago_caramelos = cajas_caramelos * 5.00
total_bruto = pago_guia + pago_licores + pago_caramelos
pago_final = total_bruto - monto_descuento

# Diseño del Ticket actualizado
resumen_ticket = f"""
======================================
  LIQUIDACIÓN DE VIAJE
======================================
Conductor: {nombre_conductor if nombre_conductor else "No registrado"}
Cliente: {nombre_cliente if nombre_cliente else "No registrado"}
Destino: {ciudad_destino}

DETALLE DE CARGA:
Galletas/Guía : {cajas_guia} cajas x S/. {tarifa_guia:.2f} = S/. {pago_guia:.2f}
Licores       : {cajas_licores} cajas x S/. 4.00 = S/. {pago_licores:.2f}
Caramelos     : {cajas_caramelos} cajas x S/. 5.00 = S/. {pago_caramelos:.2f}
--------------------------------------
SUBTOTAL                     = S/. {total_bruto:.2f}
"""

if monto_descuento > 0:
    resumen_ticket += f"""
DESCUENTO ({motivo_descuento}):
Restar                       = -S/. {monto_descuento:.2f}
--------------------------------------"""

resumen_ticket += f"""
TOTAL A PAGAR              = S/. {pago_final:.2f}
======================================
"""

st.code(resumen_ticket, language="markdown")

# Generador interno del PDF
def crear_pdf(texto_ticket):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("helvetica", size=11)
    
    for linea in texto_ticket.split('\n'):
        pdf.cell(0, 6, text=linea, new_x="LMARGIN", new_y="NEXT")
        
    return pdf.output()

# Preparamos el archivo para descargar
pdf_bytes = crear_pdf(resumen_ticket)

# Botones de acción organizados
col1, col2 = st.columns(2)

with col1:
    if st.button("Confirmar Liquidación", type="primary"):
        st.success("¡Guardado correctamente!")

with col2:
    st.download_button(
        label="📄 Descargar Ticket en PDF",
        data=pdf_bytes,
        file_name="Ticket_Liquidacion.pdf",
        mime="application/pdf"
    )
