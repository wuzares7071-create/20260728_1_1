import os
import random
import time
import requests
from bs4 import BeautifulSoup

# 1. 準備目標 URL 與搜尋條件
search_query = "吉娃娃"
url = f"https://www.bing.com/images/search?q={search_query}"

# 2. 建立儲存資料夾
output_dir = "./downloaded_imgs"
os.makedirs(output_dir, exist_ok=True)

# 3. 偽裝真實瀏覽器 Header (User-Agent)
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Accept-Language": "zh-TW,zh;q=0.9,en-US;q=0.8,en;q=0.7",
}

# 4. (可選) 如果有 Proxy/VPN 代理伺服器，可以設定在這裡
# proxies = {
#     "http": "http://123.45.67.89:8080",
#     "https": "http://123.45.67.89:8080",
# }

session = requests.Session()
session.headers.update(headers)

try:
    # 發送請求取得網頁頁面
    response = session.get(
        url, timeout=10
    )  # 若有 proxy 可加上: proxies=proxies
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # 搜尋所有圖片標籤 (以 Bing 為例，抓取 img 標籤的 src 或 murl)
    img_tags = soup.find_all("img")

    img_urls = set()
    for img in img_tags:
        src = img.get("src") or img.get("data-src")
        # 如果抓出來的是 List (AttributeValueList)，取第一個元素或轉為字串
        if isinstance(src, list):
            src = src[0] if src else None

        # 確保 src 是字串，且以 http 開頭才放入 set
        if isinstance(src, str) and src.startswith("http"):
            img_urls.add(src)

    print(f"解析到 {len(img_urls)} 個潛在圖片連結，開始下載...\n")

    # 5. 下載圖片並加上「隨機延遲」
    success_count = 0
    target_count = 80  # 目標抓取數量

    for idx, img_url in enumerate(img_urls):
        if success_count >= target_count:
            print(f"已達到目標下載數量 ({target_count} 張)，停止任務。")
            break

        file_name = os.path.join(output_dir, f"img_{str(idx+1).zfill(3)}.jpg")

        try:
            # 抓取單張圖片
            img_res = session.get(img_url, timeout=5)

            if img_res.status_code == 200:
                with open(file_name, "wb") as f:
                    f.write(img_res.content)
                success_count += 1
                print(f"[{success_count}/{target_count}] 成功下載: {file_name}")

                # 💡 防鎖核心：每次下載後隨機休息 1.5 到 3.5 秒
                sleep_time = random.uniform(1.5, 3.5)
                time.sleep(sleep_time)

        except Exception as e:
            print(f"下載失敗 ({img_url}): {e}")
            continue

except Exception as e:
    print(f"爬取過程發生錯誤: {e}")