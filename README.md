# 1.项目目录说明
```
api：api路由和端点
crud：数据库操作层，包含对数据库表对基本CRUD操作
schemas：数据交换层，用于定义请求和响应的数据结构
models：数据模型定义数据库表结构
services:业务逻辑层，处理具体的业务操作
utils:工具类和辅助函数
db：数据库相关的初始化和会话管理
logs:日志记录



五、扩展功能建议
用户认证：
使用 JWT 实现用户登录与权限控制
添加用户注册、密码重置等功能
视频上传与转码：
集成 MinIO 或阿里云 OSS 存储视频文件
使用 FFmpeg 进行视频转码与处理
推荐系统：
基于用户历史观看记录实现个性化推荐
添加热门视频、最新上线等分类推荐
数据统计：
视频播放量、评论数、点赞数等数据统计
用户活跃度分析
弹幕系统：
实现视频播放时的实时弹幕功能
这个后端架构设计提供了视频网站的核心功能，你可以根据实际需求进一步扩展和完善。
```

# FastAPI + MongoDB 视频网站后端

## 快速开始
```bash
cp .env.example .env
# 推荐 Docker
docker compose up --build
# 本地运行
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API 概览
- `POST /api/auth/register` 注册
- `POST /api/auth/login` 登录（OAuth2PasswordRequestForm）
- `GET  /api/auth/me` 当前用户
- 
- `GET  /api/categories` 分类列表
- 
- `GET  /api/videos?category_id=&page=&size=` 视频分页
- `GET  /api/videos/{id}` 视频详情
- `GET  /api/videos/{id}/comments` 评论列表
- `POST /api/videos/{id}/comments` 发表点评（需登录）
- `GET  /api/videos/{id}/is_favorite` 是否收藏（需登录）
- `POST /api/videos/{id}/favorite` 收藏/取消（需登录）


- `GET  /api/admin/videos` 全部视频
- `POST /api/admin/videos` 新建视频（管理员）
- `PUT  /api/admin/videos/{id}` 更新（管理员）
- `POST /api/admin/videos/{id}/toggle` 上下架（管理员）
- `DELETE /api/admin/videos/{id}` 删除（管理员）
- `POST /api/admin/seed` 生成示例数据（管理员）




### 1.评论需注册登陆