from datetime import datetime
from typing import Optional, List, Dict
from beanie import Document


class Video(Document):
    title: Optional[str] = None  # 标题
    cover: Optional[str] = None  # 封面
    type: Optional[str] = None  # 分类
    add_date: Optional[datetime] = datetime.now() # 创建日期
    edit_date: Optional[datetime] = None # 编辑日期
    view_count:Optional[int] = None  # 观看数
    like_count: Optional[int] = None  # 喜欢数
    dislike_count: Optional[int] = None  # 不喜欢数
    description: Optional[str] = None  # 描述
    duration: Optional[int] = None # 视频时长 分钟
    area: Optional[str] = None # 地区
    lang: Optional[str] = None # 语言
    score: Optional[float] = None # 评分
    year: Optional[int] = None  # 年份
    desc: Optional[str] = None # 简短介绍
    director: Optional[str] = None  # 导演（接口返回的字符串/数组转字符串）
    actors: Optional[List[str]] = None  # 演员列表（兼容接口的数组格式）
    genre: Optional[List[str]] = None  # 类型列表（如 ["剧情", "奇幻"]）

    video_category: Optional[str] = None # 视频分类:channel/movie/anime/shortplay

    # 电视剧
    episodes: Optional[List[int]] = None  # 剧集列表（如 [1,2,3]）
    status: Optional[str] = None  # 剧集状态（如 已完结/更新中）
    episode_videos: Optional[Dict[int, str]] = None  # 多集视频地址（key=集数，value=视频url）

    # 电影
    video_url: Optional[str] = None  # 视频

    # 动漫

    # 短剧






    class Settings:
        name = "video"
