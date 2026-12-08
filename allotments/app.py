import csv
import io
import os

from flask import Flask, redirect, request, send_from_directory, url_for 

from .db import ROOT, connect

REPORTS = ROOT / "reports"
SAFE_PAGES = {"home": "index", "plots": "search_plots"} # where ?next= may send people after login

app = Flask(__name__)
db = connect()


@app.get("/")
def index():
    return "Oakhurst Allotments: /plots?q=, /reports/<name>, /plots/<plot>/bookings.csv"


@app.get("/plots")
def search_plots():
    """Plots whose holder or crop matches ?q= (empty: all plots)."""
    q = request.args.get("q", "")
    pattern = f"%{q}%"
    rows = db.execute(
        "SELECT plot, holder, crop FROM plots WHERE holder LIKE ? OR crop LIKE ? ORDER BY plot", (pattern, pattern)
    ).fetchall()
    return {"plots": [dict(row) for row in rows]}


@app.route("/reports/<path:name>")
def report(name):
    """Committee reports kept in reports/."""
    return send_from_directory(REPORTS, name, mimetype="text/plain")


@app.route("/plots/<plot>/bookings.csv")
def bookings_csv(plot):
    """Every tool-shed booking for a plot, as CSV."""
    rows = db.execute("SELECT day,slot, tool FROM bookings WHERE plot = ? ORDER BY day, slot", (plot,))
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["day", "slot", "tool"])
    writer.writerows(tuple(row) for row in rows)
    return out.getvalue(), 200, {"Content-Type": "text/csv"}


@app.post("/login")
def login():
    """Committee sign-in is handled by the hall's door system; this only sends people back."""
    page = SAFE_PAGES.get(request.args.get("next", "home"), "index")
    return redirect(url_for(page))


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
