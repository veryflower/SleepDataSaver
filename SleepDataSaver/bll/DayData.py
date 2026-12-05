from datetime import timedelta, datetime as dt
from .Validate import Validate as vld
class DayData:
    def __init__(self, bed_time, wakeup_time, quality_level, caffeine_intake, exercise_time, stress_level, screen_time, daily_nap, noise_level, temperature_level, light_level ):
        if not vld.is_bed_time_valid(bed_time):
            raise ValueError("Invalid bed time")
        if not vld.is_wakeup_time_valid(wakeup_time):
            raise ValueError("Invalid wakeup time")
        if not vld.is_sleep_quality_valid(quality_level):
            raise ValueError("Invalid quality level")
        if not vld.is_caffeine_intake_valid(caffeine_intake):
            raise ValueError("Invalid caffeine intake")
        if not vld.is_exercise_time_valid(exercise_time):
            raise ValueError("Invalid exercise time")
        if not vld.is_stress_level_valid(stress_level):
            raise ValueError("Invalid stress level")
        if not vld.is_screen_time_valid(screen_time):
            raise ValueError("Invalid screen time")
        if not vld.is_daily_nap_valid(daily_nap):
            raise ValueError("Invalid daily nap")
        if not vld.is_noise_level_valid(noise_level):
            raise ValueError("Invalid noise level")
        if not vld.is_temperature_level_valid(temperature_level):
            raise ValueError("Invalid temperature level")
        if not vld.is_light_level_valid(light_level):
            raise ValueError("Invalid light level")

        #sleep
        self._bed_time = bed_time
        self._wakeup_time = wakeup_time
        # self._sleep_duration = sleep_duration
        self._quality_level = quality_level
        #lifestyle
        self._caffeine_intake = caffeine_intake
        self._exercise_time = exercise_time
        self._stress_level = stress_level
        self._screen_time = screen_time
        self._daily_nap = daily_nap
        #envoironment
        self._noise_level = noise_level
        self._temperature_level = temperature_level
        self._light_level = light_level


    def sleep_duration(self):
        bed = dt.strptime(self._bed_time, '%H:%M')
        wakeup = dt.strptime(self._wakeup_time, '%H:%M')
        if wakeup < bed:
            wakeup += timedelta(days=1)
        sleep_duration = wakeup - bed
        return sleep_duration