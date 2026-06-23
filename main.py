import requests
import json 
from datetime import datetime,date,timedelta
import os

today = date.today()

formated_today = today.strftime('%Y-%m-%d')



#--------GETTING DATE ABOVE------

activity = input('What excersice did you do today: ')

header_auth = {'x-app-id': os.environ['100_DAYS_OF_PYTHON_EXCER_API_ID'] ,
'x-app-key': os.environ['100_d_op_excer_api_key']}

body_info = {'query' : activity,
            "weight_kg": 75,                  
            "height_cm": 175,               
            "age": 16,                        
            "gender": "male" }

excersice_url = 'https://app.100daysofpython.dev/v1/nutrition/natural/exercise'

excercise_post = requests.post(url=excersice_url,headers = header_auth,json=body_info)

excercise_json_data = excercise_post.json()

print(excercise_json_data.keys())
print('\n')

excersice_info = excercise_json_data['exercises'][0]

formated_quantity =excersice_info['duration_min']/60
formated_quantity = formated_quantity.__round__(2)

excersice_calc_dict = {'sheet1':{'date' :  formated_today,
                        'calories' : excersice_info['nf_calories'],
                        'excercise' : excersice_info['name'],
                        'hours' : formated_quantity}

                        
}



                        

print(excersice_calc_dict)



#---------EXSERCISE DATA ABOVE--

google_sheet_url = 'https://api.sheety.co/c7219a9b12f3686568f50141d3a6cefa/kyroxExcerciseTracker/sheet1'

header = {'Authorization': os.environ['AUTH_SHEETY'] }

sheet = requests.post(url =google_sheet_url ,headers = header, json = excersice_calc_dict) 

print(sheet.json())
