from dotenv import load_dotenv
from langchain.agents import create_agent
import requests
from langchain.tools import tool


load_dotenv()

WEATHER_CODE_MAP = {
    0: "晴",
    1: "大致晴朗",
    2: "局部多云",
    3: "阴",
    45: "有雾",
    48: "冻雾",
    51: "小毛毛雨",
    53: "中等毛毛雨",
    55: "大毛毛雨",
    61: "小雨",
    63: "中雨",
    65: "大雨",
    80: "阵雨",
    81: "中等阵雨",
    82: "强阵雨",
    95: "雷雨",
}


@tool
def getweather(location: str, date: str = None) -> str:
    """
    查询指定城市的天气，支持历史日期查询。
    Args:
        location: 城市名，例如：杭州、上海、北京
        date: 日期，格式 YYYY-MM-DD，例如 2026-05-09
    """
    try:
        session = requests.Session()
        session.trust_env = False

        # 地理编码（同上）
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_params = {"name": location, "count": 1, "language": "zh", "format": "json"}
        geo_resp = session.get(geo_url, params=geo_params, timeout=10)
        geo_data = geo_resp.json()
        results = geo_data.get("results")
        if not results:
            return f"没有找到城市：{location}"

        city = results[0]
        latitude = city["latitude"]
        longitude = city["longitude"]
        city_name = city.get("name", location)
        admin1 = city.get("admin1", "")

        # 判断查询历史还是实时
        if date:
            # 历史天气接口
            weather_url = "https://archive-api.open-meteo.com/v1/archive"
            weather_params = {
                "latitude": latitude,
                "longitude": longitude,
                "start_date": date,
                "end_date": date,
                "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,weather_code",
                "timezone": "auto"
            }
        else:
            # 实时天气接口
            weather_url = "https://api.open-meteo.com/v1/forecast"
            weather_params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m",
                "timezone": "auto"
            }

        weather_resp = session.get(weather_url, params=weather_params, timeout=10)
        weather_resp.raise_for_status()
        weather_data = weather_resp.json()

        if date:
            # 解析历史数据
            daily = weather_data.get("daily", {})
            if daily:
                return (
                    f"{admin1}{city_name}在{date}的天气："
                    f"最高温{daily.get('temperature_2m_max', [None])[0]}℃，"
                    f"最低温{daily.get('temperature_2m_min', [None])[0]}℃，"
                    f"降水量{daily.get('precipitation_sum', [None])[0]}mm"
                )
        else:
            # 解析实时数据（原有逻辑）
            current = weather_data["current"]
            # ... 原有代码 ...

    except Exception as e:
        return f"天气查询异常：{e}"


agent = create_agent(
    "deepseek-chat",
    tools=[getweather]
)

response = agent.invoke({
    "messages": [
        {"role": "user", "content": "杭州2026年5月9日的天气怎么样？"}
    ]
})

for message in response['messages']:
    print(message.model_dump_json(indent=2))
    print("---------------------------------------")