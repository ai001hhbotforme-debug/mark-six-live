import json
import requests
from bs4 import BeautifulSoup

def fetch_latest_5():
    url = "https://www.cpzhan.com/liu-he-cai/all-results"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    print("開始連線到網站...")
    resp = requests.get(url, headers=headers, timeout=30)
    resp.raise_for_status()
    
    print("解析 HTML...")
    soup = BeautifulSoup(resp.text, 'html.parser')
    
    # 尋找包含資料的表格
    table = soup.find('table')
    if not table:
        raise Exception("找不到表格元素，網頁結構可能已改變！")

    rows = table.find_all('tr')
    print(f"總共找到 {len(rows)} 行資料。")

    periods = []
    
    # 反向迴圈，從最新的（最下面）開始抓
    for row in reversed(rows):
        cols = row.find_all('td')
        
        # 確保欄位數量正確 (年份, 期數, 日期, N1-N6, 特碼 -> 共 10 欄)
        if len(cols) >= 10:
            try:
                date_str = cols[2].text.strip()
                
                # 確保日期格式合理，例如包含 "-"
                if "-" not in date_str:
                    continue

                numbers = [
                    int(cols[3].text.strip()),
                    int(cols[4].text.strip()),
                    int(cols[5].text.strip()),
                    int(cols[6].text.strip()),
                    int(cols[7].text.strip()),
                    int(cols[8].text.strip())
                ]
                special = int(cols[9].text.strip())
                
                periods.append({
                    "date": date_str,
                    "numbers": numbers,
                    "special": special
                })
                print(f"成功抓取：{date_str} - {numbers} + {special}")
                
                if len(periods) == 5:
                    break
            except ValueError:
                continue
                
    if not periods:
        raise Exception("沒有成功解析出任何開獎資料！")
        
    return periods

def main():
    periods = fetch_latest_5()
    with open("latest5.json", "w", encoding="utf-8") as f:
        json.dump(periods, f, ensure_ascii=False, indent=2)
    print("成功寫入 latest5.json！")

if __name__ == "__main__":
    main()
