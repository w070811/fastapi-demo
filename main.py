from fastapi import FastAPI
from pydantic import BaseModel

# 创建一个FastAPI应用实例
app = FastAPI(title="我的第一个FastAPI项目", version="0.1.0")

# 定义一个用于请求体的数据模型
class Item(BaseModel):
    name: str
    description: str = None
    price: float

# 定义一个根路径的GET接口
@app.get("/")
async def read_root():
    return {"message": "Hello World， 欢迎来到FastAPI！"}

# 定义一个带路径参数的GET接口
@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "query": q}

# 定义一个POST接口，使用上面定义的Item模型接收JSON请求体
@app.post("/items/")
async def create_item(item: Item):
    return {"item_name": item.name, "received_price": item.price}