#!/usr/bin/env python3
"""
Weather CLI - 命令行天气预报工具
"""

import requests
import sys
import json

def get_weather(city):
    """获取天气数据"""
    url = f"https://wttr.in/{city}?format=j1"
    
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        return data
    except Exception as e:
        print(f"获取天气失败: {e}")
        return None

def display_current(data):
    """显示当前天气"""
    if not data or 'current_condition' not in data:
        print("无法获取天气数据")
        return
    
    current = data['current_condition'][0]
    
    print("\n" + "="*50)
    print(f"🌤️  当前天气")
    print("="*50)
    print(f"📍 位置: {current['localObsDateTime']}")
    print(f"🌡️ 温度: {current['temp_C']}°C ({current['temp_F']}°F)")
    print(f"🌬️ 风速: {current['windspeedKmph']} km/h")
    print(f"💧 湿度: {current['humidity']}%")
    print(f"👁️ 能见度: {current['visibility']} km")
    print(f"☁️ 天气: {current['weatherDesc'][0]}")
    print("="*50 + "\n")

def display_forecast(data):
    """显示预报"""
    if not data or 'weather' not in data:
        return
    
    weather = data['weather']
    print("📅 7天预报:")
    print("-"*40)
    
    for day in weather[:7]:
        date = day['date']
        avg = day['avgtempC']
        max_t = day['maxtempC']
        min_t = day['mintempC']
        desc = day['hourly'][0]['weatherDesc'][0]
        
        print(f"{date}: {desc} | {min_t}°C ~ {max_t}°C (平均{avg}°C)")
    print()

def main():
    # 默认城市
    city = "Shanghai"
    
    # 如果提供了命令行参数，使用参数作为城市名
    if len(sys.argv) > 1:
        city = " ".join(sys.argv[1:])
    
    print(f"🔍 正在查询 {city} 的天气...")
    
    data = get_weather(city)
    
    if data:
        display_current(data)
        display_forecast(data)
    else:
        print("❌ 查询失败，请检查城市名称")

if __name__ == "__main__":
    main()
