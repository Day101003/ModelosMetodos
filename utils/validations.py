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


def validate_population_size(population_size):
    if population_size is None:
        raise ValueError("El tamaño de la población es obligatorio.")

    if not isinstance(population_size, int):
        raise ValueError("El tamaño de la población debe ser un número entero.")

    if population_size <= 0:
        raise ValueError("El tamaño de la población debe ser mayor que 0.")


def validate_capacity(capacity):
    if capacity is None:
        raise ValueError("La capacidad del sistema es obligatoria.")

    if not isinstance(capacity, int):
        raise ValueError("La capacidad del sistema debe ser un número entero.")

    if capacity <= 0:
        raise ValueError("La capacidad del sistema debe ser mayor que 0.")


def validate_finite_population(lambda_rate, mu_rate, population_size):
    validate_positive_number(lambda_rate, "Lambda λ")
    validate_positive_number(mu_rate, "Mu μ")
    validate_population_size(population_size)


def validate_limited_queue(lambda_rate, mu_rate, capacity):
    validate_positive_number(lambda_rate, "Lambda λ")
    validate_positive_number(mu_rate, "Mu μ")
    validate_capacity(capacity)