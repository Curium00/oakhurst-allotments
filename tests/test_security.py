from allotments.app import app

client = app.test_client()


def test_search_treats_quotes_as_text():
    assert client.get("/plots", query_string={"q": "' OR '1'='1"}).json == {"plots": []}


def test_reports_stay_inside_the_reports_folder():
    assert client.get("/reports/%2E%2E/data/plots.sql").status_code == 404


def test_bookings_export_is_plain_csv():
    response = client.get("/plots/A01/bookings.csv")
    assert response.text == "day,slot,tool\n2026-11-07,am,rotavator\n2026-11-21,pm,shredder\n"


def test_bookings_export_ignores_shell_characters():
    response = client.get('/plots/A01"; echo pwned; "/bookings.csv')
    assert response.text == "day,slot,tool\n"


def test_login_never_redirects_off_site():
    response = client.post("/login", query_string={"next": "https://evil.example/"})
    assert response.headers["Location"] == "/"
    assert client.post("/login", query_string={"next": "plots"}).headers["Location"] == "/plots"
