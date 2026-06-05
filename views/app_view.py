import streamlit as st
import pandas as pd

from services.queue_service import QueueService


def format_results(results):
    return {
        "Probabilidad de uso del sistema ρ": f"{results['rho']:.4f}",
        "Probabilidad de ocio P0": f"{results['p0']:.4f}",
        "Longitud del sistema Ls": f"{results['ls']:.4f}",
        "Tiempo en el sistema Ws": f"{results['ws']:.4f}",
        "Longitud de la cola Lq": f"{results['lq']:.4f}",
        "Tiempo en la cola Wq": f"{results['wq']:.4f}",
    }


def show_results(results):
    formatted = format_results(results)

    df = pd.DataFrame(
        formatted.items(),
        columns=["Indicador", "Resultado"]
    )

    st.subheader("Resultados")
    st.table(df)


def run_app():
    st.title("Modelos de Teoría de Colas")

    service = QueueService()

    model_type = st.selectbox(
        "Seleccione el modelo",
        ["M/M/1", "M/M/s"]
    )

    st.subheader("Datos de entrada")

    lambda_rate = st.number_input(
        "Tasa de llegada λ",
        min_value=0.0,
        step=0.01
    )

    mu_rate = st.number_input(
        "Tasa de servicio μ",
        min_value=0.0,
        step=0.01
    )

    servers = None

    if model_type == "M/M/s":
        servers = st.number_input(
            "Cantidad de servidores s",
            min_value=1,
            step=1
        )

    if st.button("Calcular"):
        try:
            if model_type == "M/M/1":
                results = service.calculate_mm1(lambda_rate, mu_rate)
            else:
                results = service.calculate_mms(lambda_rate, mu_rate, int(servers))

            show_results(results)

        except ValueError as error:
            st.error(str(error))