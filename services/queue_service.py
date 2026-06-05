from models.mm1_model import MM1
from models.mms_model import MMS
from utils.validations import validate_mm1, validate_mms


class QueueService:

    def calculate_mm1(self, lambda_rate, mu_rate):
        validate_mm1(lambda_rate, mu_rate)

        model = MM1(lambda_rate, mu_rate)
        return model.calculate()

    def calculate_mms(self, lambda_rate, mu_rate, servers):
        validate_mms(lambda_rate, mu_rate, servers)

        model = MMS(lambda_rate, mu_rate, servers)
        return model.calculate()