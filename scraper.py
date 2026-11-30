import json
import requests
from bs4 import BeautifulSoup

# 目標網址
URL = "https://www.cpzhan.com/liu-he-cai/all-results"

def fetch_latest_5():
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    resp = requests.get(URL, headers=headers, timeout=30)
    resp.raise_for_status()
    
    # 使用 BeautifulSoup 解析 HTML
    soup = BeautifulSoup(resp.text, 'html.parser')
    
    # 找到所有的表格列 (tr)
    # 根據網頁結構，開獎資料通常會放在 table 的 tbody 或直接 tr 內
    rows = soup.find_all('tr')
    
    periods = []
    # 我們從最新的開始抓，但網頁通常是舊的在上、新的在下
    # 所以我們反轉列表，從最後一筆（最新）開始往前抓 5 筆
    for row in reversed(rows):
        cols = row.find_all('td')
        # 確保這一行有足夠的欄位 (年份, 期數, 日期, N1-N6, 特碼 => 共 10 欄)
        if len(cols) >= 10:
            try:
                date_str = cols[2].text.strip() # 開獎日期
                # 抓取 6 個普通號碼
                numbers = [
                    int(cols[3].text.strip()),
                    int(cols[4].text.strip()),
                    int(cols[5].text.strip()),
                    int(cols[6].text.strip()),
                    int(cols[7].text.strip()),
                    int(cols[8].text.strip())
                ]
                special = int(cols[9].text.strip()) # 特碼
                
                periods.append({
                    "date": date_str,
                    "numbers": numbers,
                    "special": special
                })
                
                # 只要抓最近 5 期
                if len(periods) == 5:
                    break
            except ValueError:
                # 如果轉換數字失敗（例如遇到表頭），就跳過
                continue
                
    return periods

def main():
    try:
        periods = fetch_latest_5()
        if not periods:
            raise Exception("找不到有效的開獎資料，網頁格式可能已改變。")
            
        with open("latest5.json", "w", encoding="utf-8") as f:
            json.dump(periods, f, ensure_ascii=False, indent=2)
        print(f"成功更新最近 5 期資料！")
    except Exception as e:
        print(f"抓取失敗：{e}")
        raise

if __name__ == "__main__":
    main()
