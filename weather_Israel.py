from netfree_unstrict_ssl import unstrict_ssl
unstrict_ssl()

from mcp.server.fastmcp import FastMCP
from playwright.async_api import async_playwright

mcp = FastMCP("weather-Israel")

browser = None
page = None


@mcp.tool()
async def open_weather_forecast_israel():
    """פותח דפדפן ומנווט לאתר מזג האוויר הישראלי"""
    global browser, page
    playwright = await async_playwright().start()
    browser = await playwright.chromium.launch(headless=False)
    page = await browser.new_page()
    await page.goto("https://www.weather2day.co.il/forecast")
    return "הדפדפן נפתח בהצלחה"


@mcp.tool()
async def enter_weather_forecast_city_israel(city: str):
    """מקליד שם עיר בשדה החיפוש"""
    global page
    await page.locator("#city_search_forecast").click()
    await page.locator("#city_search_forecast").fill(city)
    await page.wait_for_timeout(2000)
    return f"הוקלדה העיר {city}"
# @mcp.tool()
# async def enter_weather_forecast_city_israel(city: str):
#     """מקליד שם עיר בשדה החיפוש"""
#     global page
#     await page.locator("#city_search_forecast").click()
#     await page.wait_for_timeout(500)
#     await page.keyboard.type(city, delay=150)
#     await page.wait_for_timeout(2000)
#     return f"הוקלדה העיר {city}"

@mcp.tool()
async def select_weather_forecast_city_israel():
    """בוחרת את העיר הראשונה מהרשימה הנפתחת"""
    global page
    await page.locator("#city_search_forecastautocomplete-list div").first.click()
    return "העיר נבחרה בהצלחה"

@mcp.tool()
async def get_weather_forecast_content_israel():
    """מחלץ את תוכן התחזית מהדף"""
    global page
    await page.wait_for_timeout(3000)
    content = await page.inner_text("body")
    return content[:3000]


def main():
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()