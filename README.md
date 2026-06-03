# Anysearch实时联网搜索

这是一个面向 AstrBot 的 Anysearch 原生搜索插件。插件直接调用 Anysearch JSON-RPC API，不依赖 Shell 工具，因此普通用户可以通过 Bot 正常触发搜索能力，而不需要管理员级命令执行权限。

- 作者：AgIzT
- 仓库：https://github.com/AgIzT/astrbot_plugin_anysearch

## 插件优势

- 实时联网检索：适合查询新闻、文档、事实核验、产品信息和近期变化。
- 检索覆盖更广：支持网页、新闻、代码、文档、学术、图片、视频等内容类型。
- 批量查询：一次并行执行多个独立搜索，适合对比资料或快速收集多条线索。
- 网页正文提取：当搜索摘要不够时，可提取公开网页的 Markdown 正文，方便 Bot 深入阅读。
- 无 Shell 依赖：核心功能由插件内异步 HTTP 客户端完成，不会要求用户具备 Shell 工具权限。

## 指令

插件只暴露一个用户指令入口，避免在 AstrBot 指令页堆出过多子功能：

```text
/anysearch 关键词
/anysearch extract https://example.com/page
/anysearch batch 关键词1,关键词2,关键词3
```

也可以使用中文别名：

```text
/搜索 关键词
```

## LLM 工具

插件会向 AstrBot 注册以下函数工具，供大模型在对话中自动调用：

- `anysearch_search`：通用实时联网搜索，适合新闻、事实、文档和网页资料检索。
- `anysearch_extract`：提取公开网页的可读 Markdown 正文。
- `anysearch_batch_search`：并行执行 1 到 5 个搜索查询。

## 配置

`api_key` 为可选项。留空时使用 Anysearch 匿名访问；如果你希望获得更稳定的额度，可以在配置界面填入 Anysearch API Key。

## 安全说明

搜索关键词和待提取的 URL 会发送到 `https://api.anysearch.com/mcp`。请不要用本插件查询密码、私人文档、商业机密或其他敏感信息。

`anysearch_extract` 只接受公开的 `http` 和 `https` URL。插件会在调用 Anysearch 前拒绝本地地址、回环地址、私网 IP、链路本地地址、组播地址和未指定地址。
