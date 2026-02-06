# from typing import List
# from bson import ObjectId
# from db.mongodb import get_db
# from models.comment import new_comment

# async def list_comments(video_id: str) -> list[dict]:
#     cursor = get_db().comments.find({"video_id": ObjectId(video_id)}).sort("created_at", -1)
#     return [
#         {
#             "id": str(c["_id"]),
#             "video_id": str(c["video_id"]),
#             "user_id": str(c["user_id"]),
#             "username": c["username"],
#             "content": c["content"],
#             "created_at": c["created_at"].isoformat(),
#             "likes": c.get("likes", 0),
#         }
#         async for c in cursor
#     ]

# async def add_comment(video_id: str, user_id: str, username: str, content: str) -> dict:
#     doc = new_comment(video_id, user_id, username, content)
#     await get_db().comments.insert_one(doc)
#     return doc