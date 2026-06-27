from pydantic import BaseModel
from enum import Enum
# 后端使用的类
class bookModel(BaseModel):
    id:int
    title:str
    author:str
    publisher:str
    published_date:str

# 数据模型：必须继承BaseModel
class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

# 多继承写法  继承Enum类限制参数的取值是枚举对象alexnet、resnet、lenet  str:让所有枚举类成员拥有字符串特性
class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"