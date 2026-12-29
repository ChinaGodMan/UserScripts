👀 记录问题，有空更新

## 脚本待解决

- [ ] 修复 `相片區的"Always show sensitive content (始終顯示敏感內容)"功能會失效` GreasyFork [#345706](https://greasyfork.org/zh-CN/scripts/529453/discussions/345706) 我的账号敏感内容都是直接显示的，无法复现这个BUG👀
- [x] 修复 `在回复的推文详情页下载其他关联推文会错误下载本详情的图片` GitHub [#301](https://github.com/ChinaGodMan/UserScripts/issues/301) 新版本[2026.12.2]于[#391](https://github.com/ChinaGodMan/UserScripts/pull/391)解决问题
- [x] 修复 `进度条下载失败任务会造成在等待和失败两个状态同时更新，还会显示成负数` 新版本[2026.12.2]于[#391](https://github.com/ChinaGodMan/UserScripts/pull/391)解决问题

---

## 脚本待开发

- [x] 新功能 `Choose media quality for download 下载时选择媒体质量` GitHub [#381](https://github.com/ChinaGodMan/UserScripts/issues/381)
- [x] 对推文帖子中内容过滤（对出现的用户名 @xxxx 全部过滤掉）
- [x] 新功能 设置界面里面增加`{date-time-local}`
- [x] 新功能 `formatDate` 函数对返回的本地系统时区时间字符串加上“L”
- [x] 新功能 `下载时对媒体写入EXIF信息`
  - [x] 支持图片 EXIF（推文、作者、来源 URL）
  - [x] 写入从 json 获取的推文日期(统一为用户时区)
    - [x] 写入 DateTimeOriginal / CreateDate
    - [x] 写入 OffsetTime 时区信息
    - [x] 支持对 X 在2026.12月取消掉视频文件创建时间的问题写入时间
- [x] 新功能 `addButtonToMedia` 增加 [跳转/媒体/用户名] 选项
  - [x] [跳转]快速跳转帖子详情 [媒体]快速打开该用户的媒体页面 [用户名]用于显示
  - [x] 搜索时在每个媒体全部添加 `https://x.com/search?q=&src=typed_query&f=media`
  - [x] 在个人资料页的媒体页面只显示`跳转` 按钮
  - [x] 在设置里增加跳转方式 [当前页面/新窗口]
![ResizedImage_2026-12-16_02-44-02_5126.jpg](https://files.seeusercontent.com/2026/12/15/wEo9/ResizedImage_2026-12-16_02-44-02.jpg)

- [x]新功能 UI 适配移动端
- [x]新功能 增加下载进度、历史查看 UI
- [x]新功能 考虑在本地存储的`meta`中写入更多的信息，例如[下载时间] [贴文标签] [推文的媒体统计(数量、类型)] [该用户总下载了多少次]
- [x] 从 json 中获取用户19位长uid(user_results)用于文件名，在前面添加“ID”用于区分帖子id(也可以进行短编码)
  - [x] 本地进行以键保存uid，键值以数组存放用户的`screen_name`,每次下载时写入
    - [x] 浏览用户界面时，显示出该用户记录过的历史`screen_name`，如果就一个且相同就不显示,方便对本地已经用`screen_name`创建的目录进行`screen_name`映射
    - [x] 以后分类照片就用长id创建目录，不用`screen_name`创建

- [ ] 新功能 `GIF` 下载为视频时，直接进行转换
