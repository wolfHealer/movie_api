# utils/password.py
from passlib.context import CryptContext


# 初始化加密器，指定加密算法为bcrypt（业界推荐的密码哈希算法）
hash_helper = CryptContext(schemes=["bcrypt"])


def get_password_hash(password: str) -> str:
    """
    对明文密码进行加密处理
    :param password: 前端传入的明文密码
    :return: 加密后的哈希密码字符串
    """
    try:
        # 核心加密逻辑：单调用一次即可，返回加密后的密码
        hashed_pwd = hash_helper.hash(password)
        return hashed_pwd
    except Exception as e:
        raise e  # 抛出异常让上层捕获，避免静默失败


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    校验明文密码和加密后的哈希密码是否匹配（登录时核心使用）
    :param plain_password: 前端传入的明文密码
    :param hashed_password: 数据库中存储的加密哈希密码
    :return: 匹配返回True，不匹配返回False
    """
    try:
        # passlib 内置的校验方法，自动做哈希比对，无需自己写逻辑
        is_match = hash_helper.verify(plain_password, hashed_password)
        return is_match
    except Exception as e:
        raise e