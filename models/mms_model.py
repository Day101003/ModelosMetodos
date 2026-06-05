# models/mms.py

from math import factorial


class MMS:

    def __init__(self, lambda_rate, mu_rate, servers):
        self.lambda_rate = lambda_rate
        self.mu_rate = mu_rate
        self.servers = servers

    def calculate(self):

        λ = self.lambda_rate
        μ = self.mu_rate
        s = self.servers

        if λ >= (s * μ):
            raise ValueError(
                "El sistema es inestable. λ debe ser menor que s×μ."
            )

        rho = λ / (s * μ)

        a = λ / μ

        sumatoria = 0

        for n in range(s):
            sumatoria += (a ** n) / factorial(n)

        parte_final = ((a ** s) / factorial(s)) * (
            1 / (1 - rho)
        )

        p0 = 1 / (sumatoria + parte_final)

        lq = (
            p0
            * ((a ** (s + 1)))
            / (
                factorial(s - 1)
                * ((s - a) ** 2)
            )
        )

        ls = lq + a

        wq = lq / λ

        ws = ls / λ

        return {
            "rho": rho,
            "p0": p0,
            "ls": ls,
            "ws": ws,
            "lq": lq,
            "wq": wq
        }