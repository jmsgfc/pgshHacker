import requests
import time
import json

#phone=input("手机号：")
#  在下方填入你的手机号并运行代码
phone="你的手机号"
url="https://userapi.qiekj.com/common/sms/sendCode"
headers={
        "Version": "1.52.0",
        "channel": "android_app",
        "phoneBrand": "Redmi",
        "timestamp": str(int(time.time()*1000)),
        #sign: 809d23bb9d4bf6209196a28f1c229066424544236534b86a941f2508d50eb86a
        "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
        "Host": "userapi.qiekj.com",
        "Connection": "Keep-Alive",
        "Accept-Encoding": "gzip",
        "User-Agent": "okhttp/3.14.9"
}
res=requests.post(url=url,data="phone="+phone+"&template=reg",headers=headers).text
print(res)
code=input("code：")
url="https://userapi.qiekj.com/user/reg"
headers={
        "Version": "1.52.0",
        "channel": "android_app",
        "phoneBrand": "Redmi",
        "timestamp": str(int(time.time()*1000)),
        #sign: 809d23bb9d4bf6209196a28f1c229066424544236534b86a941f2508d50eb86a
        "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
        "Host": "userapi.qiekj.com",
        "Connection": "Keep-Alive",
        "Accept-Encoding": "gzip",
        "User-Agent": "okhttp/3.14.9"
}
res=json.loads(requests.post(url=url,data="channel=android_app&phone="+phone+"&verify="+code,headers=headers).text)["data"]["token"]
print("\n\n",res) 