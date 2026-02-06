# from typing import List
# from db.mongodb import get_db
# from models.category import new_category

# async def list_categories() -> list[dict]:
#     cursor = get_db().categories.find()
#     return [
#         {"id": str(c["_id"]), "name": c["name"]}
#         async for c in cursor
#     ]

# async def ensure_categories(names: list[str]) -> list[dict]:
#     db = get_db()
#     out = []
#     for n in names:
#         found = await db.categories.find_one({"name": n})
#         if not found:
#             doc = new_category(n)
#             await db.categories.insert_one(doc)
#             out.append(doc)
#         else:
#             out.append(found)
#     return out