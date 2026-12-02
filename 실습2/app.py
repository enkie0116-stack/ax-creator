import os

from flask import Blueprint, Flask, render_template

# Ingress가 /{SERVICE_NAME} 경로로 보내고 경로를 바꿔 주지 않으므로 앱이 직접 처리한다
SERVICE_NAME = os.environ.get("SERVICE_NAME", "")
BASE_PATH = f"/{SERVICE_NAME}" if SERVICE_NAME else ""

app = Flask(__name__)

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    return render_template("index.html")


app.register_blueprint(bp, url_prefix=BASE_PATH)

if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=os.environ.get("PORT"))
