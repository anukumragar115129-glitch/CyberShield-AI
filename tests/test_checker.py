from app import app
from detector import check_url


def test_fake_login_link_is_flagged():
    assert check_url("http://paypal-login-security.example.com")["score"] >= 30


def test_plain_https_link_is_low_risk():
    assert check_url("https://github.com")["verdict"] == "Low risk"


def test_ip_address_is_flagged():
    assert check_url("http://192.168.1.10/pay")["score"] >= 30


def test_api_rejects_missing_url():
    assert app.test_client().post("/check", json={}).status_code == 400
