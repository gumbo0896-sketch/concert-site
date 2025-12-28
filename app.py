from flask import Flask, request, render_template_string

app = Flask(__name__)

INDEX_HTML = """
<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <title>콘서트 예약</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    body { font-family: system-ui, -apple-system, 'Segoe UI', Roboto, 'Noto Sans KR', sans-serif; margin: 40px; }
    .container { max-width: 560px; margin: 0 auto; }
    h1 { font-size: 1.8rem; margin-bottom: 1rem; }
    form { display: grid; gap: 12px; margin-top: 8px; }
    label { font-weight: 600; }
    input[type="text"] {
      padding: 10px; font-size: 1rem; border: 1px solid #ddd; border-radius: 8px;
    }
    button {
      background: #111827; color: white; border: none; padding: 10px 14px; border-radius: 8px;
      font-size: 1rem; cursor: pointer;
    }
    button:hover { background: #0b1220; }
    .result {
      margin-top: 20px; padding: 16px; border: 1px solid #e5e7eb; border-radius: 10px; background: #f9fafb;
    }
    .footer { margin-top: 24px; color: #6b7280; font-size: .9rem; }
  </style>
</head>
<body>
  <div class="container">
    <h1>콘서트 예약</h1>
    <p>콘서트 이름을 입력하고 예약 버튼을 눌러보세요.</p>

    <form method="post" action="/reserve">
      <label for="concert">콘서트 이름</label>
      <input id="concert" name="concert" type="text" placeholder="예: 아이유 콘서트" required>
      <button type="submit">예약</button>
    </form>

    {% if message %}
    <div class="result">
      <strong>결과:</strong> {{ message }}
    </div>
    {% endif %}

    <div class="footer">
      간단한 데모입니다. 실제 결제/좌석 예약은 연결되어 있지 않습니다.
    </div>
  </div>
</body>
</html>
"""

@app.route("/", methods=["GET"])
def index():
    # 처음 페이지: 입력 폼 보여주기
    return render_template_string(INDEX_HTML, message=None)

@app.route("/reserve", methods=["POST"])
def reserve():
    # 폼으로부터 콘서트 이름 받기
    concert_name = request.form.get("concert", "").strip()
    if not concert_name:
        message = "콘서트 이름을 입력해주세요."
    else:
        message = f"'{concert_name}' 콘서트를 예약했습니다."
    return render_template_string(INDEX_HTML, message=message)

if __name__ == "__main__":
    # 개발 모드 실행
    app.run(host="127.0.0.1", port=5000, debug=True)
