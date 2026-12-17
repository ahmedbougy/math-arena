
def test_create_app(app):
    assert app.config["TESTING"] is True
