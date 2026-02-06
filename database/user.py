from models import User


async def get_user(username:str):
    """
    判断公司名称是否存在
    """
    user = await User.find_one({"username":username})
    if user:
        return user
    return False


async def create_user(username: str, password: str):
    """
    创建用户
    """
    user = User(username=username, password=password)
    await user.create()
    return user