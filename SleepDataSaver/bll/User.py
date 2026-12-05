from Validate import Validation as vld
class User:
    def __init__(self, name, age, height, weight):
        if not vld.is_valid_age(age):
            raise ValueError("Invalid age")
        if not vld.is_valid_height(height):
            raise ValueError("Invalid height")
        if not vld.is_valid_weight(weight):
            raise ValueError("Invalid weight")

        self._name = name
        self._age = age
        self._height = height
        self._weight = weight

    def bmi(self):
        bmi = self._weight / (self._height ** 2)
        if bmi < 18.5:
            bmi_level = "low"
            return bmi_level
        elif 18.5 <= bmi < 25:
            bmi_level = "ideal"
            return bmi_level
        elif 25 <= bmi < 30:
            bmi_level = "high"
            return bmi_level
        elif 30 <= bmi:
            bmi_level = "very high"
            return bmi_level
        return None
