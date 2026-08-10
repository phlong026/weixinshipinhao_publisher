# 微信视频号助手接口发布

通过调用 [视频号助手](https://channels.weixin.qq.com/platform) 网页接口，用 Python 发布**视频**与**图文**（无需浏览器自动化）。

> **免责声明**：本项目为非官方接口实现，仅供学习研究；使用风险自负。完整条款见 [DISCLAIMER.md](./DISCLAIMER.md)。

| 类型 | 助手页面 |
|------|----------|
| 视频 | https://channels.weixin.qq.com/platform/post/create |
| 图文 | https://channels.weixin.qq.com/platform/post/finderNewLifeCreate |

## 功能

- 视频发布：CDN 分片上传 → 裁剪 → `post_create`（`mediaType=4`）
- 图文发布：图片上传 → `post_create`（`mediaType=2` + `finderNewlifeDesc`）
- 媒体支持**本地路径**或 **http(s) URL**（远程文件下载后上传，结束自动删临时文件）
- 封面、位置、定时发表、话题、图文配乐
- 发布成功后解析短链（`https://weixin.qq.com/sph/...`）

## 环境

- Python 3.9+
- 依赖：`requests`、`Pillow`（读图片尺寸）；视频抽帧封面可选 `opencv-python`

```bash
pip install requests Pillow
# 可选：未传封面时从视频抽帧
pip install opencv-python
```

## 快速开始

1. 浏览器登录 [视频号助手](https://channels.weixin.qq.com/platform)，从 Cookie 中取出 `sessionid`、`wxuin` 等。
2. 填入 `main.py` 的 `cookies` 字符串。
3. 运行：

```bash
python main.py
```

或在代码中调用：

```python
from channels_publisher import ChannelsPublisher, setup_logging

setup_logging()
publisher = ChannelsPublisher(cookie="sessionid=...; wxuin=...")

# 图文
publisher.publish_images(
    image_paths=["a.jpg", "https://example.com/b.png"],
    title="图文标题",          # 必填，≤22 字
    description="正文描述",
    topics=["测试"],
    location="咖啡厅",         # 可选
    schedule=None,             # 可选定时
    music_id="78221539020626016",  # 可选配乐
)

# 视频
publisher.publish(
    video_path="video.mp4",    # 或视频 URL
    description="视频描述",
    short_title="短标题六到十六",  # 6–16 字
    topics=["故事"],
    cover_path="cover.jpg",    # 可选；不传则从视频抽帧
    location=None,
    schedule=None,
    wait_clip=True,
)
```

## 参数说明

### 位置 `location`

| 值 | 行为 |
|----|------|
| `None` / `False` | 不显示位置（默认） |
| `True` | 附近搜索第一条 |
| `"石家庄市"` / `"咖啡厅"` | 关键词搜索 |
| `{"latitude", "longitude", "city", ...}` | 手动坐标 |

### 定时 `schedule`

| 值 | 行为 |
|----|------|
| `None` | 立即发表 |
| Unix 秒 / `"2026-08-10 18:00"` / `datetime` | 定时发表 |

若定时时间 `≤ 当前时间 + 30 秒`（含已过期），自动改为立即发表。

### 图文配乐 `music_id`

传入 BGM 的 `listenId`（优先）或 `musicSid` 即可：

```python
data = publisher.get_bgm_list(type_=104, query="告白气球")
# data["items"][i]["listenItem"]["playableInfo"]["listenId"]
# 或 listenItem["musicSid"]
```

- `type_=103`：推荐
- `type_=104`：搜索（需 `query`）
- `type_=3`：收藏

### 可见性

发布后会尝试确保作品为公开可见（`visibleType=1`）。常量：`VISIBLE_PUBLIC=1` / `VISIBLE_FOLLOW=2` / `VISIBLE_SELF=3`。

## 字段限制（助手网页端）

以下来自视频号助手前端校验；服务端可能另有规则。部分账号开通 20GB/长视频能力后，视频上限会更高。

### 文案

| 字段 | 视频 | 图文 |
|------|------|------|
| **标题** | `short_title`：**6–16** 字；可选 `mpTitle`：**≤30** 字 | `title`：**≤22** 字，**必填** |
| **描述** `description` | **≤1000** 字 | **≤1000** 字 |
| **topics** | 前端未见数量上限 | 同左 |

- `topics` 会拼进描述，占用 1000 字额度。

### 图片（图文 / 封面）

| 项 | 限制 |
|----|------|
| 张数 | 图文最多 **18** 张 |
| 单张大小 | **≤ 20MB** |
| 格式 | **JPEG / JPG / PNG**（`image/jpeg,image/jpg,image/png`） |

### 视频

| 项 | 默认账号 | 开通 20GB/长视频能力后 |
|----|----------|------------------------|
| 时长 | **3 秒 ~ 2 小时** | **3 秒 ~ 8 小时** |
| 大小 | **≤ 4GB** | **≤ 20GB** |
| 格式 | **MP4 / H.264** | 同左 |
| 宽高比 | **1:3 ~ 3:1** | 同左 |

建议（前端提示，非全部硬校验）：

- 分辨率 **720p 及以上**
- 视频码率 **≤ 10Mbps**，帧率 **≤ 60fps**
- 音频 **AAC**，码率 **≥ 128kbps**，采样率 **≥ 48kHz**

其它：

- 横版视频发布时需带 `cardShowStyle=2` 与 `shareCoverUrl`（本项目会自动处理），否则可能报错 `300002`。
- 封面图同样按图片限制（≤20MB，JPEG/PNG）。

## 返回值

成功时接口 `errCode=0`，并尽量附带：

| 字段 | 说明 |
|------|------|
| `exportId` | 作品 ID |
| `shortUrl` | 短链，如 `https://weixin.qq.com/sph/...` |
| `feedUrl` | 助手侧 feed 链接 |
| `visibleType` / `visibleName` | 可见范围 |

## 项目结构

```
channels_publisher.py   # 核心：鉴权、CDN 上传、视频/图文发布
main.py                 # Cookie 与调用示例
china_city_centers.py   # 城市中心坐标（位置搜索校正）
_gen_city_centers.py    # 生成城市坐标数据（可选）
README.md
```

## 流程概要

**视频**：`auth_data` → `helper_upload_params` → 上传视频/封面 → `post_clip_video` →（可选等待结果）→ `post_create` → 解析短链  

**图文**：`auth_data` → `helper_upload_params` → 上传图片 → `post_create`（含 `finderNewlifeDesc` / 可选 `followPostInfo`）→ 解析短链  

Cookie 失效时重新从助手后台复制即可。
