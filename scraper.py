import json
import requests
from datetime import datetime

# 你需要在這裡填入實際的資料來源 URL
# 例如某個第三方六合彩 API，或 HKJC 官網
DATA_SOURCE_URL = "https://example.com/api/mark-six/latest"

def fetch_latest_5():
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    resp = requests.get(DATA_SOURCE_URL, headers=headers, timeout=30)
    resp.raise_for_status()
    raw = resp.json()

    # 假設 raw 是包含開獎記錄的列表，請根據實際格式調整
    periods = []
    for item in raw[:5]:
        periods.append({
            "date": item["date"],
            "numbers": item["numbers"][:6],
            "special": item["special"]
        })
    return periods

def main():
    try:
        periods = fetch_latest_5()
        with open("latest5.json", "w", encoding="utf-8") as f:
            json.dump(periods, f, ensure_ascii=False, indent=2)
        print(f"已更新 {len(periods)} 期資料，時間：{datetime.now()}")
    except Exception as e:
        print(f"抓取失敗：{e}")
        raise

if __name__ == "__main__":
    main()