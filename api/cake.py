import asyncio

from beanie import PydanticObjectId
from bson import ObjectId
from fastapi import APIRouter, Request, Query, HTTPException
from pymongo import UpdateOne, InsertOne

from crud.cake import update_cake_data, add_cake_data
from models import Cake
from schemas.cake import CakeInfo
from services.cake import generate_cake_query
from typing import List, Union

cake_router = APIRouter()
cake_collection = Cake



@cake_router.get('/get')
async def get_cake_list(name:str=None,discount:float=None,type:int=None, page:int=Query(default=1),size:int=Query(default=10),summary="蛋糕列表"):
    cake_query = generate_cake_query(name, discount, type)
    cake_list = await Cake.find(cake_query).skip((page-1)*size).limit(size).to_list()
    print(cake_list)
    result = {
        "data": cake_list,
        "page": page,
        "size": size
    }
    return result



@cake_router.post('/add')
async def add_or_update_cake(cake_info_list: List[CakeInfo],summary="大后台-添加/修改蛋糕"):
    """
    cake_info_list:[
    {
    "name":1,
    "price":1,
    "discount":1,
    "type":1,
    "image_url":"sssss"
    }]
    """
    if not cake_info_list:
        return {"code":400,"message":"无数据新增或修改"}
    try:
        for cake_info in cake_info_list:
            if cake_info.id:
                await update_cake_data(ObjectId(cake_info.id),cake_info.dict())

            else:
                cake = Cake(name=cake_info.name,
                            type=cake_info.type,
                            price=cake_info.price,
                            discount=cake_info.discount,
                            image_url=cake_info.image_url
                            )
                await add_cake_data(cake)
        return {"code":200,"message":"新增或修改成功"}
    except Exception as e:
        print(e)
        return {"code":400,"message":"新增或修改失败"}





# 删除指定蛋糕
@cake_router.post('/delete', summary="大后台-删除蛋糕")
async def delete_cake(id: str):
    """
    删除指定的蛋糕
    :param cake_id: 蛋糕的 ID
    :return: 删除结果
    """
    try:
        cake_id = ObjectId(id)
        result = await Cake.find_one(Cake.id == cake_id).delete()
        if result:
            return {"code": 200, "message": "蛋糕删除成功"}
        else:
            return {"code": 404, "message": "蛋糕不存在"}
    except Exception as e:
        print(e)
        return {"code": 500, "message": "删除蛋糕失败"}



