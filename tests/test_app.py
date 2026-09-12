from allotments.app import app

client = app.test_client()


def test_search_all_plots():
    assert len(client.get("/plots").json["plots"]) == 7


def test_search_by_crop():
    plots = client.get("/plots", query_string={"q": "leeks"}).json["plots"]
    assert [p["plot"] for p in plots] == ["A02", "B02"]


def test_report():
    response = client.get("/reports/2026/waiting-list.txt")
    assert response.status_code == 200
    assert "4 households" in response.text


def test_login_goes_home_by_default():
    assert client.post("/login").headers["Location"] == "/"
