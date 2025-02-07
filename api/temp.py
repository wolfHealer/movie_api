# async def order_info(id: PydanticObjectId) -> Order:
#     order = await order_collection.get(id)
#     if order:
#         return order
#
#
# async def order_info_by_order_id(order_id) -> Order:
#     """
#     通过订单列表获取订单数据
#     :param order_id:
#     :return:
#     """
#     order = await order_collection.find_one({"order_id":order_id})
#     if order:
#         return order
#
#
# async def order_info_by_open_id(open_id, page, size):
#     """
#     通过订单列表获取订单数据
#     :param order_id:
#     :return:
#     """
#     query_data = {"open_id": open_id}
#     orders = await order_collection.find(query_data).skip((page - 1) * size).limit(size).to_list()
#     total = await order_collection.find(query_data).count()
#     return {
#             "OrderInfos": orders,
#             "ItemSize": total,
#             "PageNo": page,
#             "PageCount": size,
#         }
#
#
# async def delete_order_data(id: PydanticObjectId) -> bool:
#     order = await order_collection.get(id)
#     if order:
#         temp = {"$set":{"data_status": "deleted","edit_date": datetime.now()}}
#         try:
#             await order.update(temp)
#         except:
#             return False
#         return True
#     return False
#
# async def update_order_data(id: PydanticObjectId, data: dict) -> Union[bool, Order]:
#     des_body = {k: v for k, v in data.items() if v is not None}
#     if "id" in des_body:
#         des_body.pop("id")
#     update_query = {"$set": {field: value for field, value in des_body.items()}}
#     order = await order_collection.get(id)
#     if order:
#         await order.update(update_query)
#         return order
#     return False
#
#
# async def add_refund_data(new_refund: Refund) -> Refund:
#     if new_refund.id:
#         del new_refund.id
#     new_refund.add_date = datetime.now()
#     order = await new_refund.create()
#     return order