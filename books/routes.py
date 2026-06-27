# api路由器
from typing import Optional,List
from fastapi import Header, Response, status, APIRouter
from .PydanticModel import ModelName,Item,bookModel
book_router=APIRouter()

# ctrl+shift+alt+j == 全选相同字母

# 单参数枚举选参（适应于参数多选1 比图：岗位：1、老师 2.、班主任 3、校长）
@book_router.get("/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}
    if model_name.value == "lenet":
        return {"model_name": model_name, "message": "LeCNN all the images"}
    return {"model_name": model_name, "message": "Have some residuals"}


    ##  item_dict = item.model_dump() ：实现python常见的对象数组字典列表等转化成HTTP网络能传输的通用JSON格式 直接return JSON格式
@book_router.post("/caltax")
async def create_item(item: Item):
    item_dict = item.model_dump()
    # 把pydantic对象转化成字典对象
    # 排除指定字段
    # item.model_dump(exclude={"tax"})
    # 只保留指定字段
    # item.model_dump(include={"name", "price"})
    # 排除值为 None 的字段
    # item.model_dump(exclude_none=True)
    if item.tax is not None:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax": price_with_tax})  # 给字典添加新的项
    return item_dict

@book_router.get("/greet")
async def greeted(name:Optional[str]="user",age:int=0)->dict:
    return {"message":f"hello {name}",
            "age":age}
# 查询参数 存在函数参数 不存在路径参数    混合使用路径和查询参数    可选参数作为默认值Optional
@book_router.get("/greet/{name}")
async def greet(name:str,age:int)->dict:
    return {"message":f"hello {name}",
            "age":age}

# 查看请求头部信息    status_code 默认是200
# Openapi的规范在于（可以在业务逻辑修改 responses.status_code=201）：
# 200：正常获取数据，渲染页面
# 201：弹出「创建成功」提示，自动跳转到列表页
# 400：参数校验失败，在表单上展示对应报错信息
# 401：未登录，自动跳转到登录页面
@book_router.post('/get_header',status_code=200)
async def getHeader(
# 1. 注入 Response 对象，用来动态修改响应状态码
        response: Response,
        accept:str=Header(None),
        content_type:str=Header(None),
        user_agent:str=Header(None),
        host:str=Header(None)
):
    headers={}
    headers["accept"]=accept
    headers["content-type"] =content_type
    headers["user-agent"] = user_agent
    headers["host"] = host
    response.status_code=201
    return headers;


@book_router.get('/',response_model=List[bookModel])
async def getbook()->list:
    # return books
    pass

@book_router.get('/')
async def checkbook(book_id:int)->list:
    pass
    # for book in books:
    #     if book["id"] == book_id:
    #         return book
    # raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detalis="boook not found")

@book_router.patch('/{book_id}')
async def UpdateBook(book_id:int,update_book:bookModel):
    pass

@book_router.post('/',status_code=status.HTTP_201_CREATED)
async def createbook(book:bookModel):
    # json格式序列化
    new_book=book.model_dump();
    # books.append(new_book)
    pass