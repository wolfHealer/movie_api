from fastapi import APIRouter

comment_router = APIRouter()




# 用户添加评论
comment_router.post("/add_comment",description="用户添加评论")
async def add_comment():
    pass
# 用户删除评论
comment_router.delete("/delete_comment",description="用户删除评论")
async def delete_comment():
    pass

# 获取评论列表
async def get_comment_list():
    pass


