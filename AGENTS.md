# AGENTS.md

## 项目目标

`web-info-extractor` 是一个简单的 Python 网页信息提取工具。输入一个网页 URL，输出：

- 网页 `<title>` 文本（缺少标题时为空字符串）；
- 页面中有效的超链接绝对 URL 列表（按首次出现顺序去重，仅保留 HTTP/HTTPS）；
- 去重后的链接数量。

功能通过命令行入口 `web-info-extractor <url>` 使用，也可以导入 `parse_html` 或 `WebInfoExtractor` 调用。

## 开发工具

- Python 3.12，使用 `uv` 管理环境、依赖和命令执行；
- 运行时依赖：`requests`、`beautifulsoup4`；
- 开发依赖：`pytest`、`pytest-cov`、`ruff`、`pre-commit`。

## 项目结构

```text
web-info-extractor/
├── AGENTS.md
├── README.md
├── pyproject.toml
├── uv.lock
├── .pre-commit-config.yaml
├── src/web_info_extractor/
│   ├── __init__.py      # 导出公共接口
│   ├── extractor.py     # parse_html 与 WebInfoExtractor
│   └── cli.py           # 命令行入口与输出格式
└── tests/
    ├── test_extractor.py
    └── test_cli.py
```

## 代码规范

- 业务代码放在 `src/web_info_extractor/`，测试放在 `tests/`；
- `parse_html` 只负责解析 HTML，不发起网络请求；`WebInfoExtractor` 负责请求与异常处理；
- 使用类型标注和 docstring，行宽遵循 Ruff 的 88 字符设置；
- 网络请求必须设置超时，并由 `FetchError` 包装请求异常；
- 测试使用 Fake/Mock 模拟 HTTP，不依赖真实网站；
- 不提交 `.venv/`、`.coverage`、缓存、构建产物或敏感信息。

## 测试与覆盖率

```bash
uv sync
uv run pytest
uv run pytest --cov=web_info_extractor --cov-branch --cov-report=term-missing
```

要求：自行编写的业务代码语句覆盖率达到 100%，分支覆盖率至少 50%。不得使用 `# pragma: no cover` 或排除配置来人为提高覆盖率。

## 代码质量检查

```bash
uv run ruff check .
uv run ruff format --check .
uv run pre-commit install
uv run pre-commit run --all-files
```

提交前应确保 Ruff 的 Lint 与 Format 检查通过，并让 pre-commit Hook 正常工作。

## 对 Coding Agent 的要求

- 开始修改前先阅读本文件和现有代码；
- 只做与当前任务相关的最小改动，不要随手重构无关文件；
- 新增或修改依赖时说明原因，并保留 `uv.lock` 的更新；
- 功能变更要同步补充有效测试，不准删除测试或跳过测试来让结果通过；
- 运行测试和覆盖率命令并如实报告结果，失败时先排查再继续；
- 对生成的代码进行检查，不确定的地方应在说明中明确标注；
- 不得伪造终端输出、提交记录或覆盖率数据。
