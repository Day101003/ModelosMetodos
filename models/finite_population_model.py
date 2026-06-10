
# models/finite_population_model.py
#
# Modelo de población finita (Modelo 4 - Render, Stair y Hanna)
# Cola M/M/1 donde la fuente de clientes (población) es limitada (N).
# Cada uno de los N "clientes" puede estar en el sistema (siendo
# atendido o esperando) o fuera de él (generando una nueva llegada).

from math import factorial


class FinitePopulationModel:

    def __init__(self, lambda_rate, mu_rate, population_size):
        self.lambda_rate = lambda_rate
        self.mu_rate = mu_rate
        self.population_size = population_size

    def calculate(self):

        λ = self.lambda_rate
        μ = self.mu_rate
        N = self.population_size

        # Factor de servicio (utilizado en las tablas de Peck & Hazelwood)
        x = λ / (λ + μ)

        # P0: probabilidad de que el sistema esté vacío.
        # Se calcula sumando todos los términos n = 0..N de:
        #   N! / (N - n)! * (λ/μ)^n
        sumatoria = 0

        for n in range(N + 1):
            sumatoria += (
                factorial(N) / factorial(N - n)
            ) * (λ / μ) ** n

        p0 = 1 / sumatoria

        # Lq: número promedio de clientes en la cola
        lq = N - ((λ + μ) / λ) * (1 - p0)

        # Ls (L): número promedio de clientes en el sistema
        ls = lq + (1 - p0)

        # Tasa de llegada efectiva (clientes que sí logran "llegar")
        lambda_efectiva = (N - ls) * λ

        # Wq: tiempo promedio de espera en la cola
        wq = lq / lambda_efectiva

        # Ws (W): tiempo promedio en el sistema
        ws = wq + (1 / μ)

        return {
            "x": x,
            "p0": p0,
            "ls": ls,
            "ws": ws,
            "lq": lq,
            "wq": wq,
            "lambda_efectiva": lambda_efectiva,
        }
