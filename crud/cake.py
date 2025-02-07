from typing import Union

from beanie import PydanticObjectId

from models import Cake

async def get_cake_info(manager_id: PydanticObjectId):
    pass


async def add_cake_data(cake:Cake)->Cake:
    if cake.id:
        del cake.id
    cake = await cake.create()
    return cake


async def update_cake_data(id: PydanticObjectId, data: dict) -> Union[bool, Cake]:
    des_body = {k: v for k, v in data.items() if v is not None}
    if "id" in des_body:
        des_body.pop("id")
    update_query = {"$set": {field: value for field, value in des_body.items()}}
    cake = await Cake.get(id)
    if cake:
        await cake.update(update_query)
        return cake
    return False


async def delete_cake_data(id: PydanticObjectId) -> bool:
    cake = await Cake.get(id)
    if cake:
        await cake.delete()
        return True
    return False
