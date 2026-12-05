import csv
from .DayData import DayData
class Makecsv:
    @staticmethod
    def make_csv(day):
        try:
            with open('bll/sleep_data.csv', mode='x', newline='') as file:
                writer = csv.writer(file)
                writer.writerows([
                    ['bed time', 'wake-up time', 'duration', 'sleep quality level', 'caffeine intake', 'exercise time', 'stress level', 'screen time', 'daily nap',
                     'noise level', 'temperature level', 'light level'],
                    [day._bed_time, day._wakeup_time, day.sleep_duration(), day._quality_level, day._caffeine_intake, day._exercise_time, day._stress_level, day._screen_time, day._daily_nap, day._noise_level, day._temperature_level, day._light_level]])
        except FileExistsError:
            with open('bll/sleep_data.csv', mode='a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow([day._bed_time, day._wakeup_time, day.sleep_duration(), day._quality_level, day._caffeine_intake, day._exercise_time, day._stress_level, day._screen_time, day._daily_nap, day._noise_level, day._temperature_level, day._light_level])
# @staticmethod
#     def make_csv(bed_time, wakeup_time, sleep_duration, quality_level, caffeine_intake, exercise_time, stress_level, screen_time, daily_nap, noise_level, temperature_level, light_level):
#         try:
#             with open('HMW10/sleep_data.csv', mode='x', newline='') as file:
#                 writer = csv.writer(file)
#                 writer.writerows([
#                     ['bed time', 'wake-up time', 'duration', 'sleep quality level', 'caffeine intake', 'exercise time', 'stress level', 'screen time', 'daily nap',
#                      'noise level', 'temperature level', 'light level'],
#                     [bed_time, wakeup_time, sleep_duration, quality_level, caffeine_intake, exercise_time, stress_level, screen_time, daily_nap, noise_level, temperature_level, light_level]
#                 ])
#         except:
#             with open('HMW10/sleep_data.csv', mode='a', newline='') as file:
#                 writer = csv.writer(file)
#                 writer.writerow([bed_time, wakeup_time, sleep_duration, quality_level, caffeine_intake, exercise_time, stress_level, screen_time, daily_nap, noise_level, temperature_level, light_level])


#replace bed_time, wakeup_time, sleep_duration, quality_level, etc with a god-damn list