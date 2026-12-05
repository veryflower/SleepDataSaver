# from ..models import User
# from ..models import DayData
from datetime import datetime as dt
class Validate :
#user
    @staticmethod
    def is_height_valid(height):
        if not height :
            return False
        elif not 1 < int(height) < 2.3:
            return False
        return True

    @staticmethod
    def is_weight_valid(weight):
        if not weight :
            return False
        elif 30 <= int(weight) <= 200:
            return True
        return False

    @staticmethod
    def is_age_valid(age):
        if not age :
            return False
        elif 10 < int(age) < 150:
            return True
        return False



#day data

    @staticmethod
    def is_bed_time_valid(bed_time):
        if not bed_time :
            return False
        try:
            dt.strptime(bed_time, '%H:%M')
            return True
        except ValueError:
            return False

    @staticmethod
    def is_wakeup_time_valid(wakeup_time):
        if not wakeup_time :
            return False
        try:
            dt.strptime(wakeup_time, '%H:%M')
            return True
        except ValueError:
            return False

    @staticmethod
    def is_sleep_quality_valid(sleep_quality):
        if not sleep_quality :
            return False
        elif 1<= int(sleep_quality) <= 10:
            return True
        return False

    @staticmethod
    def is_caffeine_intake_valid(caffeine_intake):
        if not caffeine_intake :
            return False
        elif 0 <= int(caffeine_intake) :
            return True
        return False

    @staticmethod
    def is_exercise_time_valid(exercise_time):
        if not exercise_time :
            return True
        try :
            dt.strptime(exercise_time, '%H:%M')
            return True
        except ValueError:
            return False

    @staticmethod
    def is_stress_level_valid(stress_level):
        if not stress_level :
            return False
        elif 1 <= int(stress_level)<= 10:
            return True
        return False

    @staticmethod
    def is_screen_time_valid(screen_time):
        if not screen_time :
            return False
        try:
            dt.strptime(screen_time, '%H:%M')
            return True
        except ValueError:
            return False

    @staticmethod
    def is_daily_nap_valid(daily_nap):
        if not daily_nap :
            return False
        try:
            dt.strptime(daily_nap, '%H:%M')
            return True
        except ValueError:
            return False

    @staticmethod
    def is_noise_level_valid(noise_level):
        if not noise_level :
            return False
        elif 1 <= int(noise_level) <= 5:
            return True
        return False

    @staticmethod
    def is_temperature_level_valid(temperature_level):
        if not temperature_level :
            return False
        elif temperature_level in ["warm", "normal", "cool"]:
            return True
        return False

    @staticmethod
    def is_light_level_valid(light_level):
        if not light_level :
            return False
        elif light_level in ["light", "dark", "half-dark"]:
            return True
        return False



