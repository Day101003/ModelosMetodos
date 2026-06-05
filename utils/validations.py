def validate_positive_number(value, field_name):
    if value is None:
        raise ValueError(f"{field_name} es obligatorio.")

    if value <= 0:
        raise ValueError(f"{field_name} debe ser mayor que 0.")


def validate_servers(servers):
    if servers is None:
        raise ValueError("La cantidad de servidores es obligatoria.")

    if servers <= 0:
        raise ValueError("La cantidad de servidores debe ser mayor que 0.")

    if not isinstance(servers, int):
        raise ValueError("La cantidad de servidores debe ser un número entero.")


def validate_mm1(lambda_rate, mu_rate):
    validate_positive_number(lambda_rate, "Lambda λ")
    validate_positive_number(mu_rate, "Mu μ")

    if lambda_rate >= mu_rate:
        raise ValueError("El sistema M/M/1 es inestable. λ debe ser menor que μ.")


def validate_mms(lambda_rate, mu_rate, servers):
    validate_positive_number(lambda_rate, "Lambda λ")
    validate_positive_number(mu_rate, "Mu μ")
    validate_servers(servers)

    if lambda_rate >= servers * mu_rate:
        raise ValueError("El sistema M/M/s es inestable. λ debe ser menor que s × μ.")