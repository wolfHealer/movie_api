# app/api/v1/category.py
from fastapi import APIRouter, HTTPException, Depends, status
from typing import List, Optional
import uuid

from app.db.mongodb import get_database
from app.models.video import Category
from app.schemas.category import CategoryCreate, CategoryUpdate

router = APIRouter()


# 获取所有分类
@router.get("/categories", response_model=List[Category])
async def get_all_categories(
        db=Depends(get_database)
):
    cursor = db.categories.find().sort("name", 1)
    categories = await cursor.to_list(None)
    return categories


# 获取分类详情
@router.get("/categories/{category_id}", response_model=Category)
async def get_category(
        category_id: str = Path(..., description="分类ID"),
        db=Depends(get_database)
):
    category = await db.categories.find_one({"_id": category_id})
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category


# 创建分类
@router.post("/categories", response_model=Category, status_code=status.HTTP_201_CREATED)
async def create_category(
        category: CategoryCreate = Depends(),
        db=Depends(get_database)
):
    # 检查分类名称是否已存在
    existing_category = await db.categories.find_one({"name": category.name})
    if existing_category:
        raise HTTPException(status_code=400, detail="Category name already exists")

    # 生成唯一ID
    category_id = str(uuid.uuid4())

    # 转换为数据库格式
    category_data = jsonable_encoder(category)
    category_data["_id"] = category_id

    # 插入数据库
    result = await db.categories.insert_one(category_data)

    if result.inserted_id:
        return await db.categories.find_one({"_id": category_id})

    raise HTTPException(status_code=500, detail="Failed to create category")


# 更新分类
@router.put("/categories/{category_id}", response_model=Category)
async def update_category(
        category_id: str = Path(..., description="分类ID"),
        category: CategoryUpdate = Depends(),
        db=Depends(get_database)
):
    # 检查分类是否存在
    existing_category = await db.categories.find_one({"_id": category_id})
    if not existing_category:
        raise HTTPException(status_code=404, detail="Category not found")

    # 检查新名称是否已存在（排除当前分类）
    if category.name and category.name != existing_category["name"]:
        name_exists = await db.categories.find_one({"name": category.name})
        if name_exists:
            raise HTTPException(status_code=400, detail="Category name already exists")

    # 更新数据
    category_data = jsonable_encoder(category)

    # 排除空值
    update_data = {k: v for k, v in category_data.items() if v is not None}

    # 执行更新
    result = await db.categories.update_one(
        {"_id": category_id},
        {"$set": update_data}
    )

    if result.modified_count:
        return await db.categories.find_one({"_id": category_id})

    return existing_category


# 删除分类
@router.delete("/categories/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_category(
        category_id: str = Path(..., description="分类ID"),
        db=Depends(get_database)
):
    # 检查分类是否存在
    existing_category = await db.categories.find_one({"_id": category_id})
    if not existing_category:
        raise HTTPException(status_code=404, detail="Category not found")

    # 检查是否有视频使用此分类
    video_count = await db.videos.count_documents({"categories": category_id})
    if video_count > 0:
        raise HTTPException(status_code=400, detail="Category is in use by videos")

    # 删除分类
    await db.categories.delete_one({"_id": category_id})

    return None