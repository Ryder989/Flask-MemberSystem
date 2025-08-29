# Flask 會員系統 Member System

這是一個使用 Flask 框架與 MongoDB 資料庫打造的簡易會員系統，具備註冊、登入、登出、錯誤處理與會員頁面等基本功能。適合用於學習 Web 後端開發與資料庫整合。

## 🔧 使用技術

- Python 3.x
- Flask
- MongoDB Atlas
- HTML /  Template
- python-dotenv（管理環境變數）

##  專案結構
member-system/ 
├── app.py               # 主程式，包含所有路由與邏輯 
├── .env                 # 環境變數（MongoDB URI、Secret Key） 
├── templates/           # HTML 模板 
│  ├── index.html 
   ├── member.html 
   ├── error.html 
   └── success.html 
   ├── requirements.txt     # 所需套件列表 
   └── README.md



##  安裝與執行方式

1. **安裝套件**
   ```bash
   pip install -r requirements.txt

MONGO_URI=你的 MongoDB 連線字串
SECRET_KEY=任意字串，用於 Flask session 加密