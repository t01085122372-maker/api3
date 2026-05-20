import requests
import os
import time

API_KEY = "56151651ddsfa11sd51s1s"
url = f"https://api.openweathermap.org/data/2.5/weather?q=Seoul&appid={API_KEY}&units=metric"

# 매번 변하지 않는 옵션값은 반복문
option = "-s 180 -p 50 -a 200 -v ko+f5"

def speak(opt, message):
    # format 메서드 대신 f-문자열을 사용
    os.system(f"espeak {opt} '{message}'")

try:
    # 1 대신 True를 사용하는 것이 파이썬에서 더 권장되는 방식
    while True:
        response = requests.get(url)
        data = response.json()
        
        temp = data["main"]["temp"]
        humi = data["main"]["humidity"]
        
        # 문자열 덧셈 대신 f-문자열을 활용
        msg = f" 기온은 {int(temp)} 도 습도는 {humi}퍼센트 입니다."
        print(msg)
        
        speak(option, msg)
        time.sleep(10.0)
        
except KeyboardInterrupt:
    pass