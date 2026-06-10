
# models/limited_queue_model.py
#
# Modelo de longitud de cola limitada (Modelo 3 - Render, Stair y Hanna)
# Cola M/M/1/K: la capacidad máxima del sistema (clientes en fila +
# cliente siendo atendido) está limitada a "capacity" (K).
# A diferencia del M/M/1 clásico, aquí SI se permite λ >= μ porque
# el sistema nunca puede crecer sin límite.

class LimitedQueueModel:

    def __init__(self, lambda_rate, mu_rate, capacity):
        self.lambda_rate = lambda_rate
        self.mu_rate = mu_rate
        self.capacity = capacity

    def calculate(self):

        λ = self.lambda_rate
        μ = self.mu_rate
        k = self.capacity

        rho = λ / μ

        # P0: probabilidad de que el sistema esté vacío
        if rho == 1:
            p0 = 1 / (k + 1)
        else:
            p0 = (1 - rho) / (1 - rho ** (k + 1))

        # Pk: probabilidad de que el sistema esté lleno (bloqueo)
        pk = (rho ** k) * p0

        # Ls (L): número promedio de clientes en el sistema
        if rho == 1:
            ls = k / 2
        else:
            ls = (rho / (1 - rho)) - (
                ((k + 1) * rho ** (k + 1)) / (1 - rho ** (k + 1))
            )

        # Tasa de llegada efectiva (los clientes que llegan cuando el
        # sistema está lleno se pierden y no entran al sistema)
        lambda_efectiva = λ * (1 - pk)

        # Lq: número promedio de clientes en la cola
        lq = ls - (1 - p0)

        # Ws (W): tiempo promedio en el sistema
        ws = ls / lambda_efectiva

        # Wq: tiempo promedio de espera en la cola
        wq = lq / lambda_efectiva

        return {
            "rho": rho,
            "p0": p0,
            "pk": pk,
            "ls": ls,
            "ws": ws,
            "lq": lq,
            "wq": wq,
            "lambda_efectiva": lambda_efectiva,
        }
