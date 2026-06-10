import streamlit as st
import pandas as pd

from services.queue_service import QueueService


def format_results(results):
    formatted = {}

    if "rho" in results:
        formatted["Probabilidad de uso del sistema ρ"] = f"{results['rho']:.4f}"

    if "x" in results:
        formatted["Factor de servicio X = λ/(λ+μ)"] = f"{results['x']:.4f}"

    formatted["Probabilidad de ocio P0"] = f"{results['p0']:.4f}"

    if "pk" in results:
        formatted["Probabilidad de sistema lleno (bloqueo) Pk"] = f"{results['pk']:.4f}"

    formatted["Longitud del sistema Ls"] = f"{results['ls']:.4f}"
    formatted["Tiempo en el sistema Ws"] = f"{results['ws']:.4f}"
    formatted["Longitud de la cola Lq"] = f"{results['lq']:.4f}"
    formatted["Tiempo en la cola Wq"] = f"{results['wq']:.4f}"

    if "lambda_efectiva" in results:
        formatted["Tasa de llegada efectiva λ_efectiva"] = f"{results['lambda_efectiva']:.4f}"

    return formatted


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
        [
            "M/M/1",
            "M/M/s",
            "M/M/1 con población finita",
            "M/M/1 con cola limitada",
        ]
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
    population_size = None
    capacity = None

    if model_type == "M/M/s":
        servers = st.number_input(
            "Cantidad de servidores s",
            min_value=1,
            step=1
        )

    if model_type == "M/M/1 con población finita":
        population_size = st.number_input(
            "Tamaño de la población N",
            min_value=1,
            step=1
        )

    if model_type == "M/M/1 con cola limitada":
        capacity = st.number_input(
            "Capacidad máxima del sistema K",
            min_value=1,
            step=1
        )

    if st.button("Calcular"):
        try:
            if model_type == "M/M/1":
                results = service.calculate_mm1(lambda_rate, mu_rate)
            elif model_type == "M/M/s":
                results = service.calculate_mms(lambda_rate, mu_rate, int(servers))
            elif model_type == "M/M/1 con población finita":
                results = service.calculate_finite_population(
                    lambda_rate, mu_rate, int(population_size)
                )
            else:
                results = service.calculate_limited_queue(
                    lambda_rate, mu_rate, int(capacity)
                )

            show_results(results)

        except ValueError as error:
            st.error(str(error))
