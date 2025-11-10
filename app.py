from flask import Flask, request, render_template_string

app = Flask(__name__)

TEMPLATE = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Multiplication Table</title>
</head>
<body>
  <h1>Multiplication Table</h1>

  <form method="post">
    <label>
      Enter a number:
      <input type="number" name="num" required>
    </label>
    <button type="submit">Show Table</button>
  </form>

  {% if num is not none %}
    <h2>Table of {{ num }}</h2>
    <table border="1" cellpadding="6" cellspacing="0">
      <tr><th>i</th><th>Result</th></tr>
      {% for i in range(1, 11) %}
        <tr>
          <td>{{ i }}</td>
          <td>{{ num }} × {{ i }} = {{ num * i }}</td>
        </tr>
      {% endfor %}
    </table>
  {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    num = None
    if request.method == "POST":
        try:
            num = int(request.form.get("num", ""))
        except (ValueError, TypeError):
            num = None
    return render_template_string(TEMPLATE, num=num)

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
