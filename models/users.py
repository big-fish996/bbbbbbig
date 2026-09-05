from datetime import datetime
from typing import Optional

from sqlalchemy import Index, String, Integer, Enum, DateTime, Text, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.sql import functions


class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "user"
    __table__args__ = (
        Index("username_UNIQUE", "username"),
        Index('phone_UNIQUE', 'phone'),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, comment="用户ID")
    # 定义用户名字段必须唯一且不能为空
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, comment="用户名")
    # 定义密码字段存储加密后的哈希值长度为255
    password: Mapped[str] = mapped_column(String(255), nullable=False, comment="密码（加密存储）")
    # 定义昵称字段可以为空
    nickname: Mapped[Optional[str]] = mapped_column(String(50), nullable=True, comment="昵称")
    # 定义头像URL字段设置默认头像地址（使用TEXT存储Base64图片数据）
    avatar: Mapped[Optional[str]] = mapped_column(Text, nullable=True, comment="头像URL",default="https://fastly.jsdelivr.net/npm/@vant/assets/cat.jpeg")
    # 定义性别字段使用枚举类型限制为male/female/unknown
    gender: Mapped[Optional[str]] = mapped_column(Enum("male", "female", "unknown"), default="unknown", nullable=True,comment="性别")
    # 定义个人简介字段设置默认提示文本
    bio: Mapped[Optional[str]] = mapped_column(String(500), nullable=True, comment="个人简介",default="这个人很懒,什么也没留下")
    # 定义手机号字段必须唯一且可以为空
    phone: Mapped[Optional[str]] = mapped_column(String(20), unique=True, nullable=True, comment="手机号")

    def __repr__(self):
        return f"<User(id = {self.id},username = {self.username},password = {self.password},nickname = {self.nickname},avatar = {self.avatar},gender = {self.gender},bio = {self.bio},phone = {self.phone})>"


class UserToken(Base):
    __tablename__ = "user_token"

    __table__args__ = (
        Index("token_UNIQUE", "token"),
        Index('fk_user_token_idx', 'user_id'),
    )

    # 定义令牌ID字段作为主键并自动递增
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, comment="令牌ID")
    # 定义用户ID字段作为外键关联到user表
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("user.id"), nullable=False, comment="用户ID")
    # 定义令牌值字段存储UUID字符串
    token: Mapped[str] = mapped_column(String(255), nullable=False, comment="令牌值")
    # 定义过期时间字段记录令牌的有效期限
    expires_at: Mapped[datetime] = mapped_column(
        # 指定字段类型为DateTime
        DateTime,
        # 该字段不能为空
        nullable=False,
        # 设置数据库层面的默认值为当前时间
        server_default=functions.now(),
        # 添加字段注释说明
        comment="过期时间",
    )


    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=functions.now(),
        comment="创建时间"
    )

    def __repr__(self):
        return f"<UserToken(id={self.id},user_id = {self.user_id}, token = {self.token}, expires_at = {self.expires_at}, created_at = {self.created_at})>"



































