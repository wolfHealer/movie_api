# app/api/v1/category.py
from fastapi import APIRouter, HTTPException, status

from models import Video
from models.category import Category
from schemas.category import CategoryCreate, UpdateCategory


category_router = APIRouter()



@category_router.get("/categories",description="获取所有分类")
async def get_all_categories():
    categories = await Category.find().to_list()
    if not categories:
        return []
    return categories



@category_router.get("/categories/{category_id}",description="获取分类详情")
async def get_category(category_id):
    category = await Category.get(category_id)
    if not category:
        raise HTTPException(status_code=404, detail="没有找到分类目录")
    return category


@category_router.post("/categories",description="创建分类")
async def create_category(create_category: CategoryCreate):
    # 检查分类名称是否已存在
    existing_category = await Category.find_one({"name": create_category.category_name})
    if existing_category:
        raise HTTPException(status_code=400, detail="该目录已经存在")

    # 插入数据库
    category = await Category(
        category_name=create_category.category_name,
    ).create()
    if category:
        return category
    raise HTTPException(status_code=500, detail="创建目录失败")





@category_router.put("/categories/{category_id}",description="更新分类")
async def update_category(category_id:str,update_category:UpdateCategory):
    # 检查分类是否存在
    existing_category = await Category.get(category_id)
    if not existing_category:
        raise HTTPException(status_code=404, detail="目录不存在")

    # 检查新名称是否已存在（排除当前分类）
    if update_category.category_name and update_category.category_name != existing_category["category_name"]:
        name_exists = await Category.find_one({"category_name": update_category.category_name})
        if name_exists:
            raise HTTPException(status_code=400, detail="该目录已经存在")
 
    # 更新数据
    category_data = existing_category.model_dump(exclude_unset=True)

    # 排除空值
    update_data = {k: v for k, v in update_category.items() if v is not None}

    # 执行更新
    result = await Category.update_one(
        {"_id": category_id},
        {"$set": update_data}
    )

    if result.modified_count:
        return await Category.find_one({"_id": category_id})

    return existing_category


# 删除分类
@category_router.delete("/categories/{category_id}", status_code=status.HTTP_204_NO_CONTENT,description="删除分类")
async def delete_category(category_id: str):
    # 检查分类是否存在
    existing_category = await Category.find_one({"_id": category_id})
    if not existing_category:
        raise HTTPException(status_code=404, detail="Category not found")
    # 检查是否有视频使用此分类
    video_count = await Video.count_documents({"category_id": category_id})
    if video_count > 0:
        raise HTTPException(status_code=400, detail="Category is in use by videos")

    # 删除分类
    await Category.delete_one({"_id": category_id})

    return None