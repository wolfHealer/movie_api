from fastapi import APIRouter

from database.user import get_user, create_user
from schemas.user import LoginParams, RegisterParams
from utils.jwt_auth import create_access_token, sign_jwt
from utils.password import get_password_hash, verify_password

user_router = APIRouter()



@user_router.post('/register',summary="用户注册")
async def register(data:RegisterParams):
    """
    1.参数完整性校验
    2.password和repassword是否一致
    3.是否已经存在
    3.成功存入数据库
    4.返回注册成功
    """
    username=data.username
    password=data.password
    repassword=data.repassword
    # 参数完整性校验
    if not all([username,password,repassword]):
        return {
            'code': 1,
            'message': '注册失败，用户名或者密码为空'
        }
    if password != repassword:
        return {
            'code':1,
            'message': '密码不一致'
        }
    # 用户是否已经存在
    user_exists = await get_user(username=username)
    if user_exists:
        return {
            'code': 1,
            'message': '用户已经存在'
        }
    # 用户不存在，存入数据库系统
    hashed_pwd = get_password_hash(password)
    user = await create_user(username, hashed_pwd)
    if not user:
        return {
            'code': 1,
            'message': '注册失败'
        }
    return {
        'code': 0,
        'message': '注册成功'
    }


@user_router.post('/login', summary="用户登录")
async def login(data:LoginParams):
    """
    1.参数完整性校验
    2.用户是否存在
    3.密码是否一致
    4.返回登录成功
    """
    # 1.参数完整性校验
    username=data.username
    password=data.password
    if not all([username,password]):
        return {
            'code': 1,
            'message': '登录失败，用户名或者密码为空'
        }
    # 2.用户是否存在
    user = await get_user(username)
    if not user:
        return {
            'code': 1,
            'message': '用户不存在'
        }
    if not verify_password(password, user.password):
        return {
            'code': 1,
            'message': '密码错误'
        }
    token_data = sign_jwt(
        user_id=str(user.id),
        username=user.username,
        is_vip=user.is_vip,
        vip_expire=user.vip_expire.timestamp() if user.vip_expire else 0
    )
    return {
        'code': 0,
        'message': '登录成功',
        'token': token_data
    }





