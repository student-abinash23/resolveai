import pytest
from app.ml.predictor import predictor

def test_vpn_category_and_priority():
    result = predictor.predict("Cisco AnyConnect gives Gateway Unreachable timeout when connecting from home")
    assert result["category"] == "Network & VPN"
    assert result["priority"] in ["High", "Medium"]
    assert "confidence_category" in result
    assert result["confidence_category"] > 0.3

def test_hardware_battery_critical():
    result = predictor.predict("Laptop battery is severely swollen and bulging out of the chassis")
    assert result["category"] == "Hardware"
    assert result["priority"] in ["Critical", "High"]

def test_security_ransomware():
    result = predictor.predict("CrowdStrike detected ransomware heuristic virus in downloads folder")
    assert result["category"] == "Security"
    assert result["priority"] == "Critical"

def test_email_outlook():
    result = predictor.predict("Outlook keeps crashing on launch with error mso20win32client.dll")
    assert result["category"] == "Email & Collaboration"
