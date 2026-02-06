from fastapi import APIRouter




user_router = APIRouter()

@user_router.post('/register',summary="用户注册",description="用户注册")
async def register(username: str, password: str):
    if not all([username,password]):
        return {
            'code':1,
            'message':'注册失败，用户名或者密码为空'
        }
    return {
        'code': 0,
        'message': '注册成功'
    }
