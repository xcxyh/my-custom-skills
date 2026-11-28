# My Custom Skills

皮克Pixel（[vnipanda.xyz](https://vnipanda.xyz/)）日常使用的自研与深度定制 Agent Skills 集合，适用于 Codex CLI、Antigravity、Claude Code 等支持 `SKILL.md` 规范的 AI 编程与创作助手。

> 仓库内所有技能均已脱敏（不包含服务器 IP、私钥、API Token 或本机绝对路径）；个人服务器真实运维配置托管在独立的私有仓库中。

## 技能目录（共 13 个）

### 1. 开发与部署 (`skills/dev-ops/`)
| Skill | 说明 |
| --- | --- |
| [`codex-delegate`](skills/dev-ops/codex-delegate/SKILL.md) | 把确定性编码、重构、单测任务非交互委派给本机 Codex CLI 执行，并做 diff 审查与校验 |
| [`deploy-aliyun-bt-static-site`](skills/dev-ops/deploy-aliyun-bt-static-site/SKILL.md) | 阿里云 ECS + 宝塔 Nginx 静态前端部署、子域名 vhost 模板与 Let's Encrypt ACME 签发流程（脱敏通用版） |

### 2. 写作与发布 (`skills/writing/`)
| Skill | 说明 |
| --- | --- |
| [`humanizer-zh`](skills/writing/humanizer-zh/SKILL.md) | 检测并去除中文文本中的 AI 写作痕迹，改写成口语化、结论先行的作者本人风格 |
| [`upload-blog-images`](skills/writing/upload-blog-images/SKILL.md) | 博客图片压缩转 WebP、内容哈希命名、推送 GitHub 图床并返回不可变 jsDelivr 链接 |
| [`xiaohongshu-images-skill`](skills/writing/xiaohongshu-images-skill/SKILL.md) | 将 Markdown / HTML 渲染为小红书 3:4 比例图文卡片 |
| [`wechat-article-formatter-skill`](skills/writing/wechat-article-formatter-skill/SKILL.md) | 将 Markdown 转为微信公众号排版 HTML，支持自动传图 |

### 3. AI 视频与视觉 (`skills/video/`)
| Skill | 说明 |
| --- | --- |
| [`script-polish`](skills/video/script-polish/SKILL.md) | 影视/短剧剧本去 AI 味精修，强化可表演动作、人物专属对白与潜台词 |
| [`video-plan`](skills/video/video-plan/SKILL.md) | 短视频、Vlog 与短片的时长、节奏、分场与脚本规划 |
| [`video-character-design`](skills/video/video-character-design/SKILL.md) | 角色设定文档与角色三视图/设定表提示词规范 |
| [`video-storyboard`](skills/video/video-storyboard/SKILL.md) | 分镜图与逐镜视频生成提示词脚本编写 |
| [`video-poster-design`](skills/video/video-poster-design/SKILL.md) | 电影感海报概念设计与提示词输出 |
| [`create-celestial-tiangong`](skills/video/create-celestial-tiangong/SKILL.md) | 东方天宫、浮空仙界、巨物尺度仙侠建筑图像/视频提示词与分镜 |
| [`soviet-storybook-grotesque`](skills/video/soviet-storybook-grotesque/SKILL.md) | 将照片转绘为复古苏式/东欧怪诞儿童绘本风格 |

## 一键安装 / 换机同步

```bash
chmod +x scripts/install.sh

# 预览将安装的目录（不实际写入）
./scripts/install.sh all --dry-run

# 同步到 ~/.codex/skills 与 ~/.gemini/config/skills
./scripts/install.sh all

# 或按需单独安装到某个工具目录
./scripts/install.sh codex
./scripts/install.sh gemini
./scripts/install.sh agents
```

## 说明

- 第三方公开技能（如飞书 `lark-*`、小云雀 `xyq-*`、`hyperframes`、`playwright`、`vercel-deploy`、小红书官方小工具 CLI 技能等）建议直接通过各自官方源安装，不重复收录在本仓库。
- 涉及真实服务器 IP 与生产配置的运维工作区已单独存放在私有仓库中。
