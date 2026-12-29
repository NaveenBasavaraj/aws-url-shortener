import secrets
import string

from flask import Flask, abort, redirect, render_template_string, request

app = Flask(__name__)

# The links live in this dictionary, in memory. Example: {"aB3xY9": "https://example.com"\}
links = {}

PAGE = """
<!doctype html>
<title>Snip</title>
<h1>Snip: a URL shortener</h1>
<form method="post" action="/shorten">
  <input name="url" type="url" placeholder="https://example.com/a/long/address" size="50" required>
  <button>Shorten</button>
</form>
<ul>
  {% for code, url in links.items() %}
    <li><a href="/{{ code }}">{{ request.host_url }}{{ code }}</a> goes to {{ url }}</li>
  {% endfor %}
</ul>
"""


def new_code():
    letters = string.ascii_letters + string.digits
    return "".join(secrets.choice(letters) for _ in range(6))


@app.get("/")
def home():
    return render_template_string(PAGE, links=links)


@app.post("/shorten")
def shorten():
    url = request.form.get("url", "").strip()
    if not url.startswith(("http://", "https://")):
        abort(400, "The address must start with http:// or https://")
    links[new_code()] = url
    return redirect("/")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/<code>")
def follow(code):
    if code not in links:
        abort(404)
    return redirect(links[code])
