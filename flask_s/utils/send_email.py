import yagmail
import os
import requests
from flask import g
import json
from addict import Dict

def send_email(body, email_data:dict={}):
    if not email_data:
        email_data = os.y.data2
    yag = yagmail.SMTP(email_data.E_USER, email_data.E_PWD, host=email_data.E_HOST)
    recipient = os.getenv("E_TO") or email_data.get("E_TO") or email_data.get("E_USER")
    send_data = [recipient, "来自my_end,", body]
    
    try:
        yag.send(*send_data)
        return True
    except Exception:
        print("邮件发送失败")
        return False
