# 源文件夹作为访问入口
from fastapi import FastAPI
# .表示当前文件所在目录
from .books.routes import book_router

version = "v1"
app=FastAPI(
    title="book",
    description="a good book",
    version=version
)

# 定义路由前缀：profile="/book"
app.include_router(book_router,prefix=f"/api/{version}/books",tags=["books"])