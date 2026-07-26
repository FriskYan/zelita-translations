# Zelita Translations 部署指南

本指南面向仓库管理员（即你），描述如何将 `remote-repo-template/` 目录部署到 GitHub。

## 一、创建 GitHub 仓库

### 1. 在 GitHub 网页创建仓库

1. 访问 https://github.com/new
2. 填写信息：
   - **Repository name**: `zelita-translations`
   - **Description**: `Zelita 翻译注入引擎的社区翻译仓库`
   - **Visibility**: **Public**（必须公开，详见下文说明）
   - **Initialize**: ❌ 不要勾选（避免与本地模板冲突）
3. 点击 `Create repository`

### 2. 关于"公开"的说明

GitHub 仓库只有两种可见性：
- **Public**：所有人可见
- **Private**：仅协作者可见

**没有"半公开"或"仅链接可见"的选项**。但你可以通过以下方式实现"公开但低调"：

| 目标 | 设置方法 |
|------|---------|
| 不被搜索引擎索引 | 仓库根目录放 `robots.txt`（GitHub 会自动处理） |
| 不出现在 GitHub 探索页 | 不加热门话题标签、不写热门描述 |
| 不会被陌生人随意 PR | 设置分支保护规则（见下文） |
| 不让陌生人 push | 默认就是这样，只有你能 push |
| 不让陌生人 fork | 默认可以 fork，但可以禁用（Settings → General → Forking） |
| 不被列在你的 GitHub Profile | 仓库页 `Stars` 旁的 `...` → `Unstar` 即可隐藏（或不 star） |

**结论**：`Public` 是必需的（jsDelivr CDN 只服务公开仓库），但可以通过禁用 fork + 分支保护让仓库"半封闭"。

### 3. 禁用 fork（可选，推荐）

如果你不希望陌生人 fork 后乱提 PR：
- 进入仓库 `Settings → General`
- 滚动到 `Pull Requests` 区域
- 取消勾选 `Allow forking`
- 保存

这样只有你能 fork，外部贡献者只能通过 issue 提交翻译文本，由你代为提交。

### 4. 设置分支保护（推荐）

防止误推 main 分支：
- 进入 `Settings → Branches`
- `Branch protection rules → Add rule`
- Branch name pattern: `main`
- 勾选：
  - ✅ `Require a pull request before merging`
  - ✅ `Require approvals`（设为 1）
  - ✅ `Require status checks to pass before merging`（选 `Validate PR`）
- 保存

## 二、初始化仓库并推送

### 1. 在本地初始化

```powershell
# 进入模板目录
cd d:\Documents\Mod\Minecraft\NeoForge\1.21.1\zelita-build-1.21.1\remote-repo-template

# 初始化 git
git init
git branch -M main

# 添加所有文件
git add .

# 首次提交
git commit -m "init: zelita-translations 仓库初始化

- 仓库结构：1.21.1/{locale}/{mod_id}.json
- CI：PR 校验 + manifest 自动生成
- 示例：abcmod zh_cn 翻译"

# 添加远程仓库（替换 {your-username} 为你的 GitHub 用户名）
git remote add origin https://github.com/{your-username}/zelita-translations.git

# 推送
git push -u origin main
```

### 2. 验证 CI 工作

推送完成后：
1. 进入仓库 `Actions` 页面
2. 应该看到 `Generate Manifest` workflow 自动运行
3. 等待它完成后，仓库根目录会出现 `_manifest.json`

## 三、配置 Zelita 引擎仓库的 Release

Zelita 翻译仓库的 CI 需要从 Zelita 引擎仓库下载 `zelita-tools.jar`，因此需要先在引擎仓库发布一个 Release。

### 1. 构建工具 jar

```powershell
cd d:\Documents\Mod\Minecraft\NeoForge\1.21.1\zelita-build-1.21.1
.\gradlew.bat toolsJar
```

产物：`build/libs/zelita-tools.jar`

### 2. 在引擎仓库创建 Release

1. 进入 `https://github.com/{your-username}/zelita-build-1.21.1/releases/new`
2. **Choose a tag**: 输入 `zelita-tools-v1`（或你喜欢的版本号），点击 `Create new tag`
3. **Release title**: `Zelita Tools v1`
4. **Attach binaries**: 拖入 `build/libs/zelita-tools.jar`
5. **发布**

### 3. 更新翻译仓库的 CI 配置

打开 `zelita-translations/.github/workflows/validate.yml`，找到：

```yaml
curl -L -o zelita-tools.jar \
  "https://github.com/friskyan/zelita-build-1.21.1/releases/latest/download/zelita-tools.jar"
```

将 `friskyan/zelita-build-1.21.1` 替换为你的实际仓库路径。

## 四、获取 jsDelivr CDN URL

仓库公开后，jsDelivr 自动可用，无需配置。

### URL 格式

```
https://cdn.jsdelivr.net/gh/{your-username}/zelita-translations@main/_manifest.json
https://cdn.jsdelivr.net/gh/{your-username}/zelita-translations@main/1.21.1/zh_cn/abcmod.json
```

### 测试

推送完成后，在浏览器访问：
```
https://cdn.jsdelivr.net/gh/{your-username}/zelita-translations@main/_manifest.json
```

如果能正常返回 JSON，说明 CDN 已生效。

**注意**：jsDelivr 有 12 小时的缓存延迟。首次推送后可能需要等待几分钟到几小时才能访问。紧急情况下可以使用 `?v=时间戳` 参数绕过缓存：

```
https://cdn.jsdelivr.net/gh/{your-username}/zelita-translations@main/_manifest.json?v=20260726
```

### 玩家配置引擎指向你的仓库

仓库部署完成后，玩家需要在 `.minecraft/config/zelita-client.toml` 中将引擎指向你的仓库：

```toml
[remote]
    enabled = true
    repo_owner = "{your-username}"   # 改成你的 GitHub 用户名（核心配置项！）
    repo_name = "zelita-translations"
    branch = "main"
    mc_version = "1.21.1"
    use_jsdelivr = true
```

**玩家通常只需改一个值**：`repo_owner`。其他项保持默认即可。

如果汉化组维护多个仓库或分支，玩家可以自由切换：
- 稳定版：`repo_owner = "your-org"` + `branch = "main"`
- 测试版：`repo_owner = "your-org"` + `branch = "dev"`
- 其他汉化组：`repo_owner = "other-hanhuazu"`

也可以让玩家拉取不同 MC 版本的翻译：
- 1.21.1：`mc_version = "1.21.1"`
- 1.20.1：`mc_version = "1.20.1"`（仓库需要先有 1.20.1/ 目录）

## 五、后续维护

### 添加新的 MC 版本支持

将来要支持 1.20.1 时：
1. 在仓库根目录创建 `1.20.1/zh_cn/` 目录
2. 放入翻译文件
3. CI 会自动把新版本加入 `_manifest.json` 的 `versions` 列表
4. 引擎端按 MC 版本过滤拉取

### 处理 PR

1. 收到 PR 后，CI 自动跑 `Validate`
2. 检查 PR 描述，确认翻译质量
3. 必要时在 PR 中讨论
4. 合并后 `Generate Manifest` workflow 会自动更新 `_manifest.json`

### 处理违规内容

如果发现违规翻译：
1. 立即在仓库 `Settings → Report abuse` 举报
2. revert 对应 commit
3. 在 issue 中说明处理结果

## 六、备份策略

建议定期备份仓库：
```powershell
# 克隆裸仓库（包含所有历史）
git clone --mirror https://github.com/{your-username}/zelita-translations.git backup
```

或者使用 GitHub 的 `Settings → Archives` 功能自动备份。
