# web-info-extractor

一个简单的 Python 网页信息提取工具：输入网页 URL，输出标题、去重后的有效超链接列表和链接数量。

## 功能

- 使用 `requests` 获取网页 HTML，设置了请求超时；
- 使用 `beautifulsoup4` 解析 HTML；
- 提取 `<title>` 文本，缺少标题时返回空字符串；
- 提取 `<a href>`，将相对链接转换为绝对链接，只保留 `http` 和 `https`；
- 按首次出现顺序去重；
- 请求失败时抛出 `FetchError`，命令行返回非零状态。

## 环境与依赖

需要 Python 3.11 及以上版本和 [uv](https://docs.astral.sh/uv/)。依赖声明在 `pyproject.toml` 中，锁定版本在 `uv.lock` 中。

```bash
uv sync
```

## 使用

```bash
uv run web-info-extractor https://example.com/
```

也可以作为模块调用：

```python
from web_info_extractor import WebInfoExtractor

info = WebInfoExtractor().extract("https://example.com/")
print(info.title, info.link_count)
```

## 测试

```bash
uv run pytest
```

## 构建软件包

```bash
uv build
```

构建结果位于 `dist/`，包含 Wheel 和 sdist。

## Docker

镜像默认命令会在容器内运行全部 pytest 测试：

```bash
docker build -t web-info-extractor:0.1.0 .
docker run --rm web-info-extractor:0.1.0
```

## 持续集成

`.github/workflows/ci.yml` 在推送到 `main` 或向 `main` 发起 Pull Request 时运行，执行 pytest、Ruff 检查、软件包构建和 Docker 镜像构建，并上传 `python-package` Artifact。
