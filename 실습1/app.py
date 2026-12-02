import os

from flask import Blueprint, Flask

# Ingress가 /{SERVICE_NAME} 경로로 보내고 경로를 바꿔 주지 않으므로 앱이 직접 처리한다
SERVICE_NAME = os.environ.get("SERVICE_NAME", "")
BASE_PATH = f"/{SERVICE_NAME}" if SERVICE_NAME else ""

app = Flask(__name__)

bp = Blueprint("main", __name__)

PAGE = """
<!doctype html>
<title>슈팅 게임</title>
<div style="text-align:center;font-family:sans-serif">
  <h1>🚀 슈팅 게임</h1>
  <p>← → 이동 / 스페이스바 발사</p>
  <canvas id="game" width="400" height="500" style="background:#111"></canvas>
</div>
<script>
const c = document.getElementById("game");
const ctx = c.getContext("2d");
const W = c.width, H = c.height;
const keys = {};
let player, bullets, enemies, score, over, frame;

function reset() {
  player = { x: W / 2 - 15, y: H - 40, w: 30, h: 20 };
  bullets = [];
  enemies = [];
  score = 0;
  over = false;
  frame = 0;
}

function shoot() {
  bullets.push({ x: player.x + player.w / 2 - 2, y: player.y, w: 4, h: 10 });
}

function hit(a, b) {
  return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
}

document.addEventListener("keydown", e => {
  keys[e.code] = true;
  if (e.code === "Space") {
    e.preventDefault();
    if (over) reset(); else shoot();
  }
});
document.addEventListener("keyup", e => keys[e.code] = false);

function update() {
  if (keys.ArrowLeft) player.x = Math.max(0, player.x - 5);
  if (keys.ArrowRight) player.x = Math.min(W - player.w, player.x + 5);

  frame++;
  if (frame % 40 === 0) {
    enemies.push({ x: Math.random() * (W - 30), y: -20, w: 30, h: 20, speed: 1 + score * 0.05 });
  }

  bullets.forEach(b => b.y -= 8);
  enemies.forEach(e => e.y += e.speed);

  bullets = bullets.filter(b => {
    const target = enemies.find(e => hit(b, e));
    if (target) {
      enemies.splice(enemies.indexOf(target), 1);
      score++;
      return false;
    }
    return b.y > -10;
  });

  enemies.forEach(e => {
    if (e.y > H || hit(e, player)) over = true;
  });
}

function draw() {
  ctx.fillStyle = "#111";
  ctx.fillRect(0, 0, W, H);

  ctx.fillStyle = "#4cf";
  ctx.fillRect(player.x, player.y, player.w, player.h);
  ctx.fillStyle = "#ff0";
  bullets.forEach(b => ctx.fillRect(b.x, b.y, b.w, b.h));
  ctx.fillStyle = "#f44";
  enemies.forEach(e => ctx.fillRect(e.x, e.y, e.w, e.h));

  ctx.fillStyle = "#fff";
  ctx.font = "16px sans-serif";
  ctx.textAlign = "left";
  ctx.fillText("점수: " + score, 10, 24);

  if (over) {
    ctx.textAlign = "center";
    ctx.font = "32px sans-serif";
    ctx.fillText("GAME OVER", W / 2, H / 2);
    ctx.font = "16px sans-serif";
    ctx.fillText("스페이스바를 눌러 다시 시작", W / 2, H / 2 + 32);
  }
}

function loop() {
  if (!over) update();
  draw();
  requestAnimationFrame(loop);
}

reset();
loop();
</script>
"""


@bp.route("/")
def index():
    return PAGE


app.register_blueprint(bp, url_prefix=BASE_PATH)

if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=os.environ.get("PORT"))
