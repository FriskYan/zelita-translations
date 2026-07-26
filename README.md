# Zelita Translations

> Zelita 翻译注入引擎的社区翻译仓库

本仓库为 [Zelita Build 1.21.1](https://github.com/friskyan/zelita-build-1.21.1) 翻译注入引擎提供翻译资源。

## 仓库结构

```
zelita-translations/
├── 1.21.1/                 ← Minecraft 版本目录
│   ├── zh_cn/              ← 简体中文（中国大陆）
│   │   ├── jei.json
│   │   └── create.json
│   ├── zh_tw/              ← 繁体中文（台湾）
│   └── zh_hk/              ← 繁体中文（香港）
├── _manifest.json          ← 自动生成的索引文件
├── README.md
├── CONTRIBUTING.md
└── .github/workflows/      ← CI 自动校验与索引生成
```

**目录约定**：
- 顶层目录 = Minecraft 版本（如 `1.21.1`）
- 版本目录下 = locale 目录（如 `zh_cn`，与 Minecraft locale 一致）
- locale 目录下 = `{mod_id}.json` 翻译文件

## 翻译文件格式

每个 `*.json` 文件对应一个模组的翻译，格式如下：

```json
{
    "version": 1,
    "mod_id": "abcmod",
    "locale": "zh_cn",
    "official_status": "none",
    "official_url": "https://github.com/xxx/abcmod",
    "official_note": "截至 2026-07-26 人工确认，模组 jar 内无 zh_cn.json",
    "entries": {
        "item.abcmod.item_a": "A 示例物品",
        "block.abcmod.block_a": "A 示例方块",
        "itemGroup.abcmod.main": "ABC 模组"
    }
}
```

字段说明：

| 字段 | 必需 | 说明 |
|------|------|------|
| `version` | 是 | 格式版本，当前为 `1` |
| `mod_id` | 是 | 目标模组 id，必须与文件名一致 |
| `locale` | 是 | 必须与所在目录对应（`zh_cn/` 下必须是 `zh_cn`） |
| `entries` | 是 | 翻译键 → 译文 |
| `official_status` | 否 | `none` / `partial` / `full`，缺省 `none` |
| `official_url` | 否 | 模组仓库 / 主页 |
| `official_note` | 否 | 审查备注 |

详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 使用方式

### 玩家手动安装

1. 下载仓库 zip：`Code → Download ZIP`
2. 解压后将 `1.21.1/zh_cn/` 下的所有 `*.json` 文件拷贝到：
   ```
   .minecraft/config/zelita/translation/data/cn/
   ```
   （locale 目录映射：`zh_cn` → `cn`、`zh_tw` → `tw`、`zh_hk` → `hk`）
3. 启动游戏，Zelita 引擎会自动加载

### 整合包作者

整合包作者可以：
- 将整个仓库作为子模块引入
- 筛选需要的模组翻译打包进整合包
- 在 `config/zelita/translation/data/` 下放置选定的翻译文件

### 引擎自动拉取（开发中）

未来 Zelita 引擎将支持自动从本仓库拉取翻译，届时无需手动下载。

玩家可在 `.minecraft/config/zelita-client.toml` 中配置远程仓库地址：

```toml
[remote]
    enabled = true
    repo_owner = "{仓库所有者用户名}"   # 改成你信任的汉化组的 GitHub 用户名
    repo_name = "zelita-translations"
    branch = "main"
    mc_version = "1.21.1"
    use_jsdelivr = true                # 国内访问快，无速率限制
```

**支持多汉化组**：玩家可以指向任何 fork 或独立维护的仓库，只需修改 `repo_owner`。
例如同时存在官方仓库 `friskyan/zelita-translations` 和某汉化组仓库 `some-hanhuazu/zelita-translations`，玩家自由选择。

## 支持的 Minecraft 版本

| 版本 | 状态 | 引擎项目 |
|------|------|---------|
| 1.21.1 | ✅ 已支持 | zelita-build-1.21.1 |
| 1.20.1 | 🚧 规划中 | — |
| 1.19.2 | 🚧 规划中 | — |

## 支持的 locale

| 短目录名 | Minecraft locale | 说明 |
|---------|-----------------|------|
| `cn` | `zh_cn` | 简体中文 |
| `tw` | `zh_tw` | 繁体中文（台湾） |
| `hk` | `zh_hk` | 繁体中文（香港） |

## 分发渠道

本仓库通过以下渠道分发（均无需 token，公开可访问）：

| 渠道 | URL 格式 | 用途 |
|------|---------|------|
| **jsDelivr CDN**（推荐） | `https://cdn.jsdelivr.net/gh/{user}/zelita-translations@main/...` | 国内访问快，无速率限制 |
| GitHub Raw | `https://raw.githubusercontent.com/{user}/zelita-translations/main/...` | 实时同步，但有速率限制 |
| Release zip | GitHub Releases 页面 | 整合包作者批量下载 |

## 贡献

欢迎贡献翻译！详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## License

本仓库采用 [MIT License](LICENSE)。

- **仓库结构、CI 脚本、文档**：遵循 MIT，可自由使用、修改、分发（包括商用），但需保留版权声明
- **翻译内容**：为模组原作品的衍生作品，版权归原作者所有；贡献者按 MIT 协议授权本仓库使用

贡献即表示同意按 MIT 协议授权你的贡献内容。
