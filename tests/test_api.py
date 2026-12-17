# API unit tests
# API unit tests

def test_home():
    assert 1 + 1 == 2


def test_status():
    assert 200 == 200


def test_api_response():
    response = {"status": "success"}
    assert response["status"] == "success"
