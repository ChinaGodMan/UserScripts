# **🛠️Twitter 媒体下载 更新日志**

### **📅 2026.12.21.2**

### 修改内容

### 1. 修复单文件下载文件名失效变成随机 UUID 的问题（关联 #365）
- **原因**：多文件打包 ZIP 在非 Firefox 浏览器中使用 `fetch` + 同源 `Blob` + `<a download>` 下载，文件名始终正常；而单文件（及关闭打包的多文件）直接调用 `GM_download`，在部分油猴下载模式 / 浏览器环境下容易丢失 `name` 参数并回退为内部 `blob:` URL 的随机 UUID（如 `2a95767d-b603-471d-9fac-152eac3eaf00.mp4`）。
- **修复**：非 Firefox 浏览器下，单文件与不打包多文件改为使用与 ZIP 一致的 `fetch` → `Blob` → `<a download>` 方式下载；若 `fetch` 异常自动回退到 `GM_download`（Firefox 保持原 `GM_download` 逻辑），同时将 `URL.revokeObjectURL` 释放延迟延长至 60s 避免大文件下载中断。

### 2. 修复多项隐藏 Bug
- **导出 Markdown 历史**：将 `invalid_chars` 提升为模块内共享变量，修复 `generateMarkdown` 中报 `ReferenceError: invalid_chars is not defined` 的问题；下载完成时顺手缓存推文摘要（`download_history_meta`，清空历史时同步清除），导出时优先读取本地缓存，旧记录按 3 并发 + 150ms 间隔分批拉取，单条已删/受限推文自动降级为纯链接，避免触发 `429` 或中断整次导出。
- **引用推文与卡片推文**：
  - 引用推文增加 `TweetWithVisibilityResults`（`result.tweet`）解包。
  - 仅当原推文和引用推文**同时**含媒体时才弹窗二选一；若只有引用推文含媒体则直接下载引用推文（并使用引用推文的 `rest_id`）。
  - 调整 `card` 判断顺序：先判断是否有可下载媒体，不再误杀同时带卡片字段的媒体推文；确实无媒体时再提示链接卡片不支持。
- **接口异常与进度条计数**：
  - `fetchJson` 补齐 `cookies.ct0` 空值检查、HTTP 状态码检查与已删/受限推文处理；`click()` 整体包裹 `try/catch`，失败后正确恢复按钮状态并可重试，不再卡死转圈。
  - 修复 `TODO.md` 中记录的进度条失败计数问题（ZIP 拉取失败补上 `thread--`，等待数改为 `Math.max(0, tasks.length - thread)`，不再出现负数）。
- **文件名与 ZIP 命名优化**：
  - 兼容 X 新版 `user_results.result.core` 用户名字段与 `note_tweet` 长推文正文，补充 `<` `>` 及控制字符过滤。
  - 多文件 ZIP 命名去除首个文件的 `-0.jpg` 冗余后缀（同类型如 `..._photo.zip`，混合媒体为 `..._media.zip`）。
  - 对超长文件名做 UTF-8 字节级安全截断（限制 240 字节内、不截断 Emoji 代理对、优先压缩 `{full-text}` 并保留后缀与 `status-id`），同时防止文件名以 `.` 开头变成隐藏文件。

## 验证情况
- 已在 X 页面实测单视频/单图/多文件 ZIP 下载，文件名均恢复正常。
- 已通过仓库 `npm run lint`（ESLint）及末尾换行符检查。
- 已通过单文件、引用推文、卡片推文、`429` 异常恢复、混合 ZIP 命名、长中文截断与 Markdown 历史导出模拟测试。

---


## **📅 2026.11.30.1**

**修复**: 🔨 因 X 更新网页样式，同步更新脚本 [Peter-JXL](https://github.com/Peter-JXL)修复于[#376](https://github.com/ChinaGodMan/UserScripts/pull/376)<br>

---

### **📅 2025.04.28.1719**

**新增**: 导出下载历史为 `MarkDown`,代码来自 GreasyFork 用户[SteveSun](https://greasyfork.org/users/1462808)发布于[#296680](https://greasyfork.org/scripts/495368/discussions/296680#comment-589869)<br>
**截图**: ![2025.04.28](https://s2.loli.net/2025/04/28/qZDoaHuUF7gK1XI.png)

---

### **📅 2025.04.28.1503**

**修复**: 2025.04.28,修复了`Api`在失效后后无法正常下载媒体的问题<br>
**修复**: 修复代码来自 GreasyFork 用户[goemon2017](https://greasyfork.org/users/1462596)发布的[#296626-589742](https://greasyfork.org/scripts/423001/discussions/296626#comment-589742)<br>

---

### **📅 2025.03.13.0544**

**新增**: • 启用自定义打包为`zip`功能,允许手动设置 [#292483](https://greasyfork.org/scripts/529453/discussions/292483)<br>
**截图**: ![zip.png](https://s2.loli.net/2025/03/13/ue7V5Hg31SBfv2I.png) <br>
**修复**: • 使原脚本的下载进度能被显示.

---

### **📅 2025.03.13.0246**

**新增**: • 支持对转发的推文视频和图片进行下载<br>
**测试地址**: [Elon Musk](https://x.com/elonmusk/status/1899865564773859555) <br>
**测试截图**: ![el.png](https://s2.loli.net/2025/03/13/L5gcNm7XvAGxsnw.png) <br>
**新增**: 对于含有链接的帖子中显示的预览截图不予下载,并添加提示 <br> ![link.png](https://s2.loli.net/2025/03/13/e4EsrYtjHXRzMTh.png) <br>
**新增**: 对于媒体文件提取为空时,直接报错.<br>

---

### **📅 2025.03.11.0811**

**新增**: • 批量下载时,打包为一个 zip 文件

---

### **📅 2025.12.01.01**

**新增**: • 当检测到推文包含引用推文且引用推文含有媒体时，弹出对话框让用户选择下载原始推文还是引用推文的媒体 [#235](https://github.com/ChinaGodMan/UserScripts/pull/235)  

---
