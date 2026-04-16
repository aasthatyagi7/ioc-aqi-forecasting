# agent.py - GenAI Powered Agent
import google.generativeai as genai
import os

# Setup (FREE API from aistudio.google.com)
genai.configure(api_key=os.getenv("GEMINI_API_KEY", "YOUR_API_KEY_HERE"))
llm = genai.GenerativeModel("gemini-1.5-flash")

def generate_why_llm(forecast_peak, category, trend, top_feature, direction, H):
    """GenAI generates WHY sentence"""
    prompt = f"""You are an air quality analyst at IOC Mathura Refinery.
    Write ONE sentence (max 25 words) explaining this forecast to an HSE officer:
    - Peak AQI: {forecast_peak:.0f} ({category}) in {H} hours
    - Trend: {trend}
    - Main driver: {top_feature} {direction}
    Start with 'Forecast shows...' Use simple English."""
    
    try:
        return llm.generate_content(prompt).text.strip()
    except:
        return f"Forecast shows {forecast_peak:.0f} AQI due to {top_feature} {direction}."

def run_agent(forecast_values, actual_aqi, top_feature, direction):
    """Stage 9 Agent from your doc"""
    forecast_peak = max(forecast_values)
    current = actual_aqi.iloc[-1]
    trend = "rising" if forecast_values[0] > current + 15 else "stable"
    
    # IF-THEN rules
    if forecast_peak >= 401:
        alert = "ACTION"
    elif forecast_peak >= 301:
        alert = "ADVISORY"
    elif trend == "rising":
        alert = "WATCH"
    else:
        alert = "NORMAL"
    
    # GenAI WHY
    why = generate_why_llm(forecast_peak, alert, trend, top_feature, direction, len(forecast_values))
    
    checklist = {
        "NORMAL": ["Continue monitoring", "Log readings"],
        "WATCH": ["Increase monitoring", "Notify supervisor"],
        "ADVISORY": ["Alert HSE", "Reduce emissions"],
        "ACTION": ["Stop operations", "Notify CPCB", "Evacuate"]
    }
    
    return {"alert": alert, "why": why, "checklist": checklist[alert]}
