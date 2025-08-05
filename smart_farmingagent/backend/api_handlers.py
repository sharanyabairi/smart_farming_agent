# backend/api_handlers.py
import os

class APIRetriever:
    def __init__(self):
        # load keys from env if needed later
        pass

    def get_weather(self, region: str):
        if not region:
            return "No region provided"
        # mock response
        return "Expected rainfall: 12 mm tomorrow, Avg temp: 28°C, Humidity: 70%."

    def get_mandi_rate(self, crop: str, region: str = None):
        if not crop:
            return "Crop not specified"
        # mock sample prices - you can add logic by region
        sample_prices = {
            "tomato": "₹26 per kg (avg Grade A)",
            "wheat": "₹2200 per quintal (sample)",
            "rice": "₹2000 per quintal (sample)"
        }
        return sample_prices.get(crop.lower(), "No data (mock)")

    def get_soil_info(self, region: str):
        if not region:
            return "No region provided"
        return "Soil Type: Loamy; pH: 6.8 (mock data)"

    def get_pest_alerts(self, region: str):
        return "No major pest alerts in the next 7 days (mock)."
