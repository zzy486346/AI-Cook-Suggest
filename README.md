# AI-Cook-Suggest

AI-Cook-Suggest 是一个基于 FastAPI、LangGraph 和 LangChain 的智能做饭建议 Agent 项目。用户可以输入食材清单或上传食材图片，系统会结合多模态模型和 Tavily Web 搜索，生成菜谱推荐、营养/难度评分和推荐理由。

## 项目能力

- 食材文本或图片输入
- 基于 LangGraph/LangChain 的 Agent 编排
- Tavily Web 搜索菜谱
- SQLite checkpoint 保存会话上下文
- FastAPI 提供流式聊天接口
- 阿里云 OSS 预签名上传接口
- `app/static/` 内置前端静态页面

## 项目结构

```text
app/
  agents/          Agent 与菜谱推荐逻辑
  api/v1/          FastAPI 路由
  common/          日志等通用工具
  models/          Pydantic 请求模型
  static/          前端静态构建产物
langchain-study/   LangChain/LangGraph 学习示例
langgraph.json     LangGraph 配置，暴露 chief_agent
pyproject.toml     Python 依赖配置
uv.lock            uv 锁文件
```

## 拉取后需要新增的本地配置

仓库不会提交密钥、本地数据库和虚拟环境。拉取项目后需要自己新增：

1. 安装 Python 3.13 和 `uv`。
2. 在项目根目录创建 `.env` 文件。
3. 准备本地 checkpoint 数据库目录。
4. 根据需要配置阿里云 OSS bucket。

`.env` 示例：

```env
DASHSCOPE_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
DASHSCOPE_API_KEY=your_dashscope_api_key
TAVILY_API_KEY=your_tavily_api_key

OSS_BUCKET=your_oss_bucket
OSS_ENDPOINT=oss-cn-beijing.aliyuncs.com
OSS_ACCESS_KEY_ID=your_oss_access_key_id
OSS_ACCESS_KEY_SECRET=your_oss_access_key_secret
```

注意：当前 `app/agents/personal.py` 使用 `../db/personal_chief.db` 保存 LangGraph checkpoint。如果从项目根目录启动，请先创建上一级 `db` 目录：

```powershell
mkdir ..\db
```

## 安装依赖

```powershell
uv sync
```

该命令会根据 `pyproject.toml` 和 `uv.lock` 创建环境并安装依赖。

## 启动项目

启动 FastAPI 服务：

```powershell
uv run python -m app.main
```

默认访问地址：

```text
http://127.0.0.1:8001
```

启动 LangGraph 开发服务：

```powershell
uv run langgraph dev
```

`langgraph.json` 中注册的图为：

```text
chief_agent -> app/agents/personal.py:agent
```

## 常用接口

- `POST /api/v1/chat/stream`：流式聊天，传入 `message`、`thread_id`，可选 `image_url`。
- `GET /api/v1/chat/messages?thread_id=xxx`：获取会话历史。
- `DELETE /api/v1/chat/messages?thread_id=xxx`：清空会话历史。
- `GET /api/v1/oss/presign?filename=xxx.jpg`：获取 OSS 上传预签名 URL。

请求示例：

```json
{
  "message": "我有鸡蛋、西红柿和青椒，推荐几道菜",
  "image_url": "",
  "thread_id": "demo-user"
}
```

## 开发说明

当前项目不是传统 RAG 项目，没有向量库、Embedding、文档切分和本地知识库检索链路。它主要依靠 Agent 工具调用、Web 搜索和会话 checkpoint 实现智能菜谱推荐。

提交代码前请确认 `.env`、`.venv/`、数据库文件和缓存文件没有被加入版本控制。
