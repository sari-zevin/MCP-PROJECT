# 🌦️ MCP Weather Israel

MCP Server שמספק תחזית מזג אוויר לערים בישראל באמצעות Playwright.

## 📖 תיאור
במקום להשתמש ב-API, השרת פותח דפדפן אמיתי, נכנס לאתר weather2day.co.il ושולף את התחזית בדיוק כמו משתמש אנושי.

הפרויקט מדגים שימוש ב-MCP Server עם Playwright לשליטה בדפדפן, כך שה-AI יכול לבצע פעולות בדפדפן בדיוק כמו משתמש אנושי.

## 🛠️ התקנה
1. שכפלי את הריפו:
git clone <הקישור שלך>

2. היכנסי לתיקייה:
cd project-template

3. התקיני את התלויות:
uv sync

4. התקיני את Playwright:
uv run playwright install chromium

5. צרי קובץ `.env` עם המפתח שלך:
ANTHROPIC_API_KEY=המפתח-שלך

## 🚀 הרצה
uv run host.py

## 💬 דוגמאות לשאלות
- מה מזג האוויר בתל אביב?
- מה התחזית לירושלים?
- מה מזג האוויר בחיפה?
- what is the weather in tel aviv?

## 🧩 כלים (Tools)
- open_weather_forecast_israel — פותח דפדפן ונכנס לאתר מזג האוויר
- enter_weather_forecast_city_israel — מקליד שם עיר בשדה החיפוש
- select_weather_forecast_city_israel — בוחרת את העיר מהרשימה הנפתחת
- get_weather_forecast_content_israel — מחלץ את התחזית מהדף ומחזיר ל-AI

## 🛠️ סטאק טכנולוגי
- MCP SDK — פרוטוקול לחיבור כלים ל-AI
- Playwright — ספריית אוטומציה לדפדפן
- Anthropic Claude — המודל שמפעיל את הכלים