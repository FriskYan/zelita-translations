# 贡献指南

感谢你为 Zelita 翻译仓库做贡献！本指南帮助你快速上手。

## 贡献流程

### 1. Fork 仓库

点击仓库右上角的 `Fork` 按钮，将仓库 fork 到你的 GitHub 账号下。

### 2. Clone 到本地

```bash
git clone https://github.com/{你的用户名}/zelita-translations.git
cd zelita-translations
git remote add upstream https://github.com/{原仓库用户名}/zelita-translations.git
```

### 3. 创建分支

```bash
git checkout -b add-jei-zh_cn
```

分支命名建议：
- `add-{mod_id}-{locale}` —— 新增模组翻译
- `update-{mod_id}-{locale}` —— 更新已有翻译
- `fix-{mod_id}-{locale}` —— 修复翻译错误

### 4. 生成翻译底稿

使用 Zelita 工具从模组 jar 自动提取翻译键：

```bash
# 下载 zelita-tools.jar（从 Zelita 引擎仓库的 Release 页面）
java -jar zelita-tools.jar GenLangFromMod <mod.jar> --mc-dir . --locale cn
```

这会在 `1.21.1/zh_cn/` 下生成 `{mod_id}.json` 模板，所有 value 为空字符串。

**注意**：
- 必须使用与目标 MC 版本对应的 mod jar
- 已存在的文件不会被覆盖

### 5. 填写翻译

打开生成的 JSON 文件，将 `entries` 中的空字符串填上译文：

```json
{
    "version": 1,
    "mod_id": "jei",
    "locale": "zh_cn",
    "entries": {
        "jei.item.recipe": "配方",          ← 填入译文
        "jei.item.search": "搜索"
    }
}
```

**翻译注意事项**：
- 翻译键（key）必须与模组 `en_us.json` 完全一致，**不要手打**，从底稿复制
- 译文可以是任意文本，支持 Minecraft 格式化代码（`§a`、`§l` 等）
- 未翻译的 key 保持空字符串 `""` 即可（引擎会跳过空值）
- `%s`、`%d` 等占位符必须保留，不要翻译

### 6. 校验

提交前务必校验：

```bash
java -jar zelita-tools.jar Validate --mc-dir .
```

校验项：
- ✅ JSON 能否解析
- ✅ `mod_id` 与文件名一致
- ✅ `locale` 与所在目录一致
- ⚠️ key 含前后空格（WARN）
- ⚠️ `official_status` 不合法（WARN）

### 7. 提交并推送

```bash
git add 1.21.1/zh_cn/jei.json
git commit -m "add: jei zh_cn translation (1247 entries, 100% coverage)"
git push origin add-jei-zh_cn
```

提交信息格式建议：
- `add: {mod_id} {locale} translation ({n} entries, {coverage}% coverage)`
- `update: {mod_id} {locale} translation ({changed} entries changed)`
- `fix: {mod_id} {locale} - 修复 xxx 翻译错误`

### 8. 创建 Pull Request

回到 GitHub 网页，点击 `Compare & pull request`，填写 PR 描述：

```markdown
## 新增翻译

- 模组：jei
- locale：zh_cn
- MC 版本：1.21.1
- 条目数：1247
- 覆盖率：100%

## 备注

（可选：翻译来源、特殊处理说明等）
```

CI 会自动校验你的 PR，通过后即可合并。

## 文件格式规范

### 必须遵守

1. **文件名** = `{mod_id}.json`，与 `mod_id` 字段一致
2. **目录** = `{mc_version}/{locale}/`，与 `locale` 字段一致
3. **version** = `1`
4. **entries 中的 key** 必须来自模组的 `en_us.json`，不能自创
5. **JSON 编码** = UTF-8（无 BOM）

### 可选字段

| 字段 | 何时填写 |
|------|---------|
| `official_status` | 人工确认模组自带翻译状态后填写（`none`/`partial`/`full`），仅用于覆盖率统计 |

> `official_url` / `official_note` 字段已废弃。模组上游信息请写在 PR 描述里。

## 同步模组版本更新

模组更新后可能新增/删除翻译键，使用 SyncKeys 工具同步：

```bash
java -jar zelita-tools.jar SyncKeys <new-mod.jar> --target 1.21.1/zh_cn/jei.json --mc-dir .
```

- 新增 key → 追加，value 为空
- 删除 key → 不删，标记 `_orphan`（人工决定是否清理）
- 已有 key → 不动

## 繁中脚手架

简中翻译完成后，可以用 CnToTw 工具生成繁中底稿：

```bash
java -jar zelita-tools.jar CnToTw --mc-dir . --source 1.21.1/zh_cn/jei.json --target tw
```

**注意**：这只是脚手架，繁中翻译必须人工审核。术语、习惯用语、IT 用词差异都需要人工调整。

## 常见问题

### Q: 我可以修改别人的翻译吗？

A: 可以，但请在 PR 描述中说明修改原因。如果原作者有不同意见，请在 PR 中讨论。

### Q: 模组自带了 zh_cn.json，我还需要贡献吗？

A: 如果模组自带的翻译已经足够好，不需要。本仓库的目的是补充模组未提供的翻译。如果模组自带翻译有问题，可以贡献修正版本，引擎会优先使用模组自带的非空翻译。

### Q: 我翻译的 key 在游戏里没生效？

A: 检查以下几点：
1. key 是否与模组 `en_us.json` 完全一致（大小写敏感）
2. value 是否为空字符串（空值会被跳过）
3. 运行 `Validate` 工具检查格式
4. 检查模组是否真的加载了

### Q: 我可以贡献英文（en_us）翻译吗？

A: 本仓库专注于中文翻译（zh_cn/zh_tw/zh_hk）。英文翻译应该贡献给模组原作者。

## 行为准则

- 尊重其他贡献者
- 翻译内容不得包含违规、政治敏感、广告等不当内容
- 不得恶意覆盖他人翻译
- PR 审核秉持技术中立，只看翻译质量和格式规范
