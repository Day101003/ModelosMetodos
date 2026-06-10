from models.mm1_model import MM1
from models.mms_model import MMS
from models.finite_population_model import FinitePopulationModel
from models.limited_queue_model import LimitedQueueModel
from utils.validations import (
    validate_mm1,
    validate_mms,
    validate_finite_population,
    validate_limited_queue,
)


class QueueService:

    def calculate_mm1(self, lambda_rate, mu_rate):
        validate_mm1(lambda_rate, mu_rate)

        model = MM1(lambda_rate, mu_rate)
        return model.calculate()

    def calculate_mms(self, lambda_rate, mu_rate, servers):
        validate_mms(lambda_rate, mu_rate, servers)

        model = MMS(lambda_rate, mu_rate, servers)
        return model.calculate()

    def calculate_finite_population(self, lambda_rate, mu_rate, population_size):
        validate_finite_population(lambda_rate, mu_rate, population_size)

        model = FinitePopulationModel(lambda_rate, mu_rate, population_size)
        return model.calculate()

    def calculate_limited_queue(self, lambda_rate, mu_rate, capacity):
        validate_limited_queue(lambda_rate, mu_rate, capacity)

        model = LimitedQueueModel(lambda_rate, mu_rate, capacity)
        return model.calculate()