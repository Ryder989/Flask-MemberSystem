from dotenv import load_dotenv
import os
load_dotenv()

# 初始化連線資料
import pymongo
client=pymongo.MongoClient(os.getenv("MONGO_URI"))
#("mongodb+srv://a0981724831:Asd96969@mycluster.qwd6w8h.mongodb.net/")
db=client.memger_system
print("資料庫連線成功")
collection=db.users # 選擇操作 USERS 集合

# 初始化Flask伺服器
from flask import *
app=Flask(
    __name__,
    static_folder="public",
    static_url_path="/"
)
app.secret_key= os.getenv("SECRET_KEY")
#"any string but secret"
# 處理路由
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/member")
def member():
    if "nickname" in session:
        return render_template("member.html")
    else:
        return redirect("/")

@app.route("/success")
def success():
    return render_template("success.html")

@app.route("/error")
def error():
    message=request.args.get("msg","發生錯誤")
    return render_template("error.html",data=message)

@app.route("/signup",methods=["POST"])
def signup():
    # 從前端接受資料
    nickname=request.form["nickname"]
    email=request.form["email"]
    password=request.form["password"]
# 根據資料，和資料庫互動
    collection=db.users
    # 檢查會員集合是否有相同EMAIL 資料
    result=collection.find_one({
        "email":email
    })
    if result != None: 
        return redirect("/error?msg=信箱已被註冊")
    # 把資料放進資料庫，完成註冊。
    else: 
        collection.insert_one({
            "nickname":nickname,
            "email":email,
            "password":password
        })
        return redirect("/success")

@app.route("/login", methods=["POST"])
def login():
    # 從前端接受資料
    email = request.form["email"]
    password = request.form["password"]

    # 根據資料，和資料庫互動
    collection = db.users
    # 檢查會員集合是否有相同 EMAIL 資料
    result = collection.find_one({
        "$and": [
            {"email": email},
            {"password": password}
        ]
    })
    if result ==None: 
        return redirect("/error?msg=帳號密碼輸入錯誤")
    else:
        # 重新導向會員介面，並在 session 紀錄會員資訊
        session["nickname"]=result["nickname"]
        return redirect("/member")

@app.route("/logout")
def logout():
    del session["nickname"]
    return redirect("/")


app.run(port=3000)

