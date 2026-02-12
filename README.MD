# 政策文件分析 2.0

基于 Claude 的 PDF 政策文件分析工具：上传多份 PDF，输入分析需求，由 AI 结合文档内容进行智能分析并返回结果。

## 技术栈

- **后端**：FastAPI + Uvicorn，使用 PyMuPDF 解析 PDF，通过 Anthropic API 调用 Claude 进行分析
- **前端**：Streamlit，提供上传、输入与分析结果展示（含一键复制）

## 项目结构

```
peng_test/
├── backend/           # 后端服务
│   ├── main.py        # FastAPI 应用与 /analyze 接口
│   ├── config.py      # 配置与 .env 加载
│   └── .env           # 环境变量（需自行创建，勿提交）
├── frontend/          # 前端界面
│   └── app.py         # Streamlit 应用
├── requirements.txt   # Python 依赖
└── README.MD
```

## 环境要求

- Python 3.x（建议 3.10+）
- [Anthropic API Key](https://console.anthropic.com/)（用于调用 Claude）

## 安装与运行

### 1. 创建虚拟环境并安装依赖

```bash
cd /path/to/peng_test
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. 配置后端环境变量

在 `backend/` 目录下创建 `.env` 文件：

```env
ANTHROPIC_API_KEY=你的_API_Key
CLAUDE_MODEL=claude-sonnet-4-5-20250929
```

- `ANTHROPIC_API_KEY` 必填；未配置时启动会报错。
- `CLAUDE_MODEL` 可选，不填则使用上述默认模型。

### 3. 启动后端

在项目根目录下进入 `backend` 并启动：

```bash
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

后端默认地址：`http://localhost:8000`。

### 4. 启动前端

**新开一个终端**，激活同一虚拟环境后：

```bash
cd frontend
streamlit run app.py
```

浏览器访问 Streamlit 提示的地址（通常为 `http://localhost:8501`）。

### 5. 使用方式

1. 在页面中上传一个或多个 PDF 文件。
2. 在「分析需求」框中输入你的问题或任务说明。
3. 点击「开始分析」，等待后端与 Claude 处理。
4. 查看分析结果，可使用「一键复制」复制到剪贴板。

> 分析可能较久，前端请求超时设置为 300 秒；若文档很大或需求复杂，请耐心等待。

## API 说明

### POST `/analyze`

上传 PDF 并提交分析任务。

- **请求**：
  - `files`：一个或多个 PDF 文件（multipart/form-data）
  - `prompt`：分析需求文本（form 字段）
- **响应**：JSON，例如 `{"analysis": "..."}`，其中 `analysis` 为 Claude 返回的文本。

示例（curl）：

```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "files=@policy1.pdf" \
  -F "files=@policy2.pdf" \
  -F "prompt=请对比这两份政策的异同点"
```

## 注意事项

- `.env` 含敏感信息，请勿提交到版本库；可参考上述内容在本地新建。
- 后端需先启动并保持运行，前端才能正常调用分析接口。
- 大文档或复杂任务会占用较多 token，请注意 API 用量与成本。

