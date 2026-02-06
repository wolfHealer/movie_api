# utils/jwt_auth.py 【视频网站FastAPI后端专用完整版】
import time
from typing import Dict, Optional, Union
import jwt
from jwt import PyJWTError, ExpiredSignatureError, DecodeError
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

# 你的原有导入，完全保留
from config.config import Settings


# ===================== 基础配置 - 视频网站专属 =====================
# 全局只实例化一次配置，提升性能
settings = Settings()
SECRET_KEY = settings.secret_key
ALGORITHM = "HS256"  # 加密算法不变，HS256足够用+性能好

# ========== 视频网站专属：双Token的有效期配置（行业最优值） ==========
# 1. 访问令牌：短期有效，用于所有业务请求（比如刷视频、看详情、点赞收藏）
# 视频网站推荐：1小时 → 安全性高，被盗用风险低，过期自动无感刷新
ACCESS_TOKEN_EXPIRE_SECONDS = 3600  # 1小时
# 2. 刷新令牌：长期有效，仅用于刷新过期的access_token，不参与业务请求
# 视频网站推荐：7天 → 用户登录一次，7天内不用重复登录，体验极佳
REFRESH_TOKEN_EXPIRE_SECONDS = 60 * 60 * 24 * 7  # 7天

# ========== 视频网站专属：用户角色/权限枚举（核心！） ==========
# 视频网站必备的权限分级，后端所有接口都靠这个做权限校验
USER_ROLE = {
    "visitor": "visitor",       # 游客（未登录，只能看免费视频）
    "normal": "normal",         # 普通用户（已登录，看免费+部分会员试看）
    "vip": "vip",               # VIP用户（付费会员，看所有VIP视频）
    "svip": "svip",             # 超级VIP（全站无限制）
    "admin": "admin"            # 管理员（后台管理）
}

# ========== 令牌黑名单：用户退出/改密码/封号时，立刻失效令牌（核心安全机制） ==========
# 生产环境建议替换为 Redis 存储（效率更高），这里先用字典做基础实现，够用
TOKEN_BLACK_LIST = set()

# FastAPI 自带的OAuth2令牌获取规则：从请求头的 Authorization: Bearer <token> 中获取
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/user/login")

# ===================== 视频网站专用 - 核心重构+新增函数 =====================
def create_access_token(payload: dict, expires_delta: Optional[int] = None) -> str:
    """
    生成【访问令牌】access_token - 视频网站核心业务令牌
    :param payload: 令牌载荷，存放用户核心信息
    :param expires_delta: 过期秒数，不传则用默认1小时
    """
    to_encode = payload.copy()
    # 设置过期时间
    if expires_delta:
        expire = time.time() + expires_delta
    else:
        expire = time.time() + ACCESS_TOKEN_EXPIRE_SECONDS
    to_encode.update({"exp": expire, "token_type": "access"})
    # 生成令牌
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def create_refresh_token(payload: dict, expires_delta: Optional[int] = None) -> str:
    """
    生成【刷新令牌】refresh_token - 视频网站用户无感登录核心
    :param payload: 令牌载荷，只存必要信息：user_id，减少数据量
    :param expires_delta: 过期秒数，不传则用默认7天
    """
    to_encode = payload.copy()
    if expires_delta:
        expire = time.time() + expires_delta
    else:
        expire = time.time() + REFRESH_TOKEN_EXPIRE_SECONDS
    to_encode.update({"exp": expire, "token_type": "refresh"})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def sign_jwt(user_id: str, username: str, role: str = USER_ROLE["normal"], is_vip: bool = False, vip_expire: int = 0):
    """
    ✅ 视频网站用户【登录核心函数】- 替代你原有的sign_jwt
    生成双令牌：access_token + refresh_token，返回给前端
    :param user_id: 用户唯一ID（必传）
    :param username: 用户名（前端展示用）
    :param role: 用户角色 visitor/normal/vip/svip/admin
    :param is_vip: 是否是VIP用户
    :param vip_expire: VIP到期时间戳（0=非VIP/永久）
    :return: {"access_token": "...", "refresh_token": "..."}
    """
    # 载荷：视频网站用户必备字段，按需增减，只存非敏感信息！！！
    payload = {
        "user_id": user_id,
        "username": username,
        "role": role,
        "is_vip": is_vip,
        "vip_expire": vip_expire
    }
    # 生成双令牌
    access_token = create_access_token(payload)
    # refresh_token = create_refresh_token({"user_id": user_id})
    # return {
    #     "access_token": access_token,
    #     "refresh_token": refresh_token,
    #     "token_type": "bearer"  # 规范写法，告诉前端令牌类型
    # }
    return access_token

def decode_jwt(token: str, token_type: str = "access") -> Union[dict, None]:
    """
    解析令牌+校验有效性+校验令牌类型，返回解析后的载荷，无效返回None
    :param token: 前端传入的令牌
    :param token_type: 令牌类型 access/refresh
    """
    try:
        # 解码令牌，自动校验签名+过期时间
        decoded_token = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        # 校验令牌类型是否匹配
        if decoded_token.get("token_type") != token_type:
            return None
        # 校验是否在黑名单（退出登录/改密码的令牌）
        if token in TOKEN_BLACK_LIST:
            return None
        return decoded_token
    except ExpiredSignatureError:
        # 令牌过期，精准捕获，方便前端做刷新逻辑
        return None
    except DecodeError:
        # 令牌签名错误/被篡改
        return None
    except PyJWTError:
        # 其他JWT相关错误
        return None

def add_token_blacklist(token: str) -> None:
    """
    ✅ 视频网站必备：将令牌加入黑名单
    场景：用户退出登录、修改密码、账号封禁时调用，立刻让令牌失效
    """
    TOKEN_BLACK_LIST.add(token)

def refresh_access_token(refresh_token: str) -> Union[Dict[str, str], None]:
    """
    ✅ 视频网站核心体验函数：无感刷新令牌
    前端检测到access_token过期后，调用此函数，用有效的refresh_token换取新的access_token
    无需用户重新登录！！！这是视频网站用户体验的重中之重
    :param refresh_token: 前端传入的刷新令牌
    :return: 新的access_token 或 None
    """
    # 解析刷新令牌
    refresh_data = decode_jwt(refresh_token, token_type="refresh")
    if not refresh_data:
        return None
    # 刷新令牌有效，获取user_id，重新生成access_token
    user_id = refresh_data.get("user_id")
    # 这里可以根据user_id从数据库查询最新的用户信息（是否VIP、角色等），保证数据最新
    # 示例：db.user.find_one({"user_id": user_id}) 拿到最新的username/role/is_vip等
    payload = {
        "user_id": user_id,
        "username": refresh_data.get("username", ""),
        "role": refresh_data.get("role", USER_ROLE["normal"]),
        "is_vip": refresh_data.get("is_vip", False),
        "vip_expire": refresh_data.get("vip_expire", 0)
    }
    new_access_token = create_access_token(payload)
    return {"access_token": new_access_token, "token_type": "bearer"}



# ===================== FastAPI 依赖注入鉴权（视频网站专用，核心推荐） =====================
# 所有需要登录的接口，直接用这个依赖，一行代码完成鉴权，FastAPI灵魂用法
async def get_current_user(token: str = Depends(oauth2_scheme)) -> dict:
    """依赖注入：校验用户是否已登录，返回用户信息"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="令牌无效、过期或未登录，请重新登录",
        headers={"WWW-Authenticate": "Bearer"},
    )
    user_data = decode_jwt(token)
    if not user_data:
        raise credentials_exception
    return user_data

async def get_current_vip_user(current_user: dict = Depends(get_current_user)) -> dict:
    """依赖注入：校验用户是否是【VIP用户】（视频网站核心鉴权）"""
    vip_exception = HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="您不是VIP用户，无权观看此视频",
    )
    # 校验是否是VIP + VIP是否到期
    if not current_user.get("is_vip") or (current_user.get("vip_expire") != 0 and current_user.get("vip_expire") < time.time()):
        raise vip_exception
    return current_user


async def get_current_admin(current_user: dict = Depends(get_current_user)) -> dict:
    """依赖注入：校验是否是管理员"""
    admin_exception = HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="无管理员权限",
    )
    if current_user.get("role") != USER_ROLE["admin"]:
        raise admin_exception
    return current_user