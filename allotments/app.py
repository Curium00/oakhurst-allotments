import subprocess

from flask import Flask, abort, redirect, request

from .db import ROOT, connect

REPORTS = ROOT / "reports"

app = Flask(__name__)
db = connect()


@app.get("/")
def index():
    return "Oakhurst Allotments: /plots?q=, /reports/<name>, /plots/<plot>/bookings.csv"


@app.get("/plots")
def search_plots():
    """Plots whose holder or crop matches ?q= (empty: all plots)."""
    q = request.args.get("q", "")
    rows = db.execute(
        f"SELECT plot, holder, crop FROM plots WHERE holder LIKE '%{q}%' OR crop LIKE '%{q}%' ORDER BY plot"
    ).fetchall()
    return {"plots": [dict(row) for row in rows]}


@app.route("/reports/<path:name>")
def report(name):
    """Committee reports kept in reports/."""
    try:
        with open(REPORTS / name, encoding="utf-8") as f:
            return f.read(), 200, {"Content-Type": "text/plain; charset=utf-8"}
    except FileNotFoundError:
        abort(404)


@app.route("/plots/<plot>/bookings.csv")
def bookings_csv(plot):
    """Every tool-shed booking for a plot, as CSV."""
    query = f"SELECT day, slot, tool FROM bookings WHERE plot = '{plot}' ORDER BY day, slot"
    result = subprocess.run(
        f'sqlite3 -csv -header data/oakhurst.db "{query}"', shell=True, capture_output=True, text=True, cwd=ROOT
    )
    return result.stdout, 200, {"Content-Type": "text/csv"}


@app.post("/login")
def login():
    """Committee sign-in is handled by the hall's door system; this only sends people back."""
    return redirect(request.args.get("next", "/"))


if __name__ == "__main__":
    app.run(debug=True)
