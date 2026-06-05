
# models/mm1.py

class MM1:

    def __init__(self, lambda_rate, mu_rate):
        self.lambda_rate = lambda_rate
        self.mu_rate = mu_rate

    def calculate(self):

        λ = self.lambda_rate
        μ = self.mu_rate

        if λ >= μ:
            raise ValueError(
                "El sistema es inestable. λ debe ser menor que μ."
            )

        rho = λ / μ

        p0 = 1 - rho

        ls = λ / (μ - λ)

        ws = 1 / (μ - λ)

        lq = (λ ** 2) / (μ * (μ - λ))

        wq = λ / (μ * (μ - λ))

        return {
            "rho": rho,
            "p0": p0,
            "ls": ls,
            "ws": ws,
            "lq": lq,
            "wq": wq
        }