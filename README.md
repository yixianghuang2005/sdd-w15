# AI 讀書卡片產生器（老師參考版）

貼上一段課堂筆記、選擇難度，系統請 Groq 產生 3 張「問題／答案」複習卡片。

## 執行

1. `pip install -r requirements.txt`
2. 複製 `.env.example` 成 `.env`，填入自己的 Groq key
3. `python app.py`（沒有 key：`python app.py --fake`）

## 測試

`python -m pytest -q`（不需要 key）

## 分層

| 檔案 | 職責 |
|---|---|
| config.py | 設定 |
| ai_client.py | AI 呼叫（真的 Groq 與假的 AI） |
| service.py | 應用邏輯 |
| app.py | 介面 |

## 分工表

| 成員編號 | 姓名 | 學號 | GitHub 帳號 |
|---|---|---|---|
| 1 | | | yixianghuang2005 |
| 2 | | | xuelin123yt |
| 3 | | | s1132234 |
| 4 | | | X1anYz |

## 使用方式
1. 啟動網頁後貼上 1000 字以內的課堂筆記。
2. 選擇難度並按「產生卡片」。
3. 沒有 API key 時，以 python app.py --fake 測試畫面。
4. 測試一律使用假的 AI，不需要真正的 key。