# 예시 파일입니다. 실제 실습 코드로 교체하세요.
import os
from flask import Blueprint, Flask

SERVICE_NAME = os.environ.get("SERVICE_NAME", "")
app = Flask(__name__)
