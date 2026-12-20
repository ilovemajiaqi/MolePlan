<div align="center">

<img src="docs/logo.png?v=2" width="88" alt="MolePlan logo"/>

# 分子计划 MolePlan

**大学生的校园学习助手 —— 课表 · 笔记 · 待办 · 番茄钟 · AI 助手 · 洗衣机位**

[![Release](https://img.shields.io/github/v/release/ilovemajiaqi/MolePlan?style=flat-square&label=%E6%9C%80%E6%96%B0%E7%89%88%E6%9C%AC)](https://github.com/ilovemajiaqi/MolePlan/releases)
[![Platform](https://img.shields.io/badge/%E5%B9%B3%E5%8F%B0-Android_·_Web_·_%E5%90%8E%E5%8F%B0-2EA44F?style=flat-square)](#-在线体验)
[![Flutter](https://img.shields.io/badge/Flutter-App-0553B1?style=flat-square&logo=flutter&logoColor=white)](https://flutter.dev)
[![FastAPI](https://img.shields.io/badge/FastAPI-%E5%90%8E%E7%AB%AF-009688?style=flat-square)](https://fastapi.tiangolo.com)
[![Vue3](https://img.shields.io/badge/Vue_3-Web_·_%E7%AE%A1%E7%90%86%E5%90%8E%E5%8F%B0-42B883?style=flat-square&logo=vuedotjs&logoColor=white)](https://vuejs.org)
[![License](https://img.shields.io/badge/License-CC_BY--NC--SA_4.0-lightgrey?style=flat-square)](./LICENSE)

*The campus study assistant for college students: schedule, notes, pomodoro and an AI agent — with an admin console.*

</div>

<img src="docs/hero.jpg?v=2" alt="MolePlan 三端预览" width="100%"/>

## 🚀 在线体验

**无需注册，开箱即用**——线上不是一页 PPT，而是一个已经跑起来的完整校园环境：**300 多名真实用户**从 10 月中旬起陆续注册，课表、待办、笔记、番茄钟、AI 对话和每一条埋点都是真实使用留下的；活跃曲线、页面热度、Token 消耗随时在运营大屏上跳动。

注册需要注册码：线上只发过两个码（`8888`、`1111`），后台「注册码」页能看到它们各自带进来了多少用户。

| 端 | 入口 | 演示账号 | 密码 | 权限 |
|---|---|---|---|---|
| **Web 端** | <https://1.92.90.5/app/> | `13027681498` | `demo12345678` | 普通用户视角，全部功能可用 |
| **App 端** | [下载 APK](#-下载安装) | 同一账号 | 同上 | 与 Web 端同一账号体系 |
| **管理后台** | <https://1.92.90.5/admin/> | `demo_viewer` | `viewonly2026` | **只读**（analyst 角色）：可浏览概览 / 用户 / 设备 / 运营分析，任何修改操作会被后端拒绝（403），密钥页仅显示打码值 |

> ⚠️ 体验时请勿在演示账号存放个人数据；后台演示号被刻意限制为只读。

## ✨ 它能做什么

| | 功能 | 说明 |
|---|---|---|
| 📅 | **课表** | 教务系统直连导入或手动排课，周视图、学期管理、单双周节次 |
| ✅ | **待办** | 任务清单、计划任务同步、作业提醒、卡片式确认 |
| 📝 | **笔记** | 端侧存储优先（正文留在手机，服务端只同步摘要），AI 总结、图片附件、收藏与日记 |
| ⏱ | **番茄钟** | 专注记录与统计，专注数据进入运营分析 |
| 🤖 | **AI 助手** | 真实工具调用而非聊天套壳：查日程 / 答笔记 / 建待办 / 查洗衣机位 / 控制水阀，SSE 流式回复，多 Agent 人设（柚子 · 琪琪 · 绵绵 · AI 群聊） |
| 🧺 | **洗衣机位** | 宿舍楼洗衣机实时占用查询 |
| 📊 | **管理后台** | 运营大屏、用户/设备/注册码、版本中心、Token 用量与成本上限、密钥管理（打码）、审计日志 |

## 📸 截图

<div align="center">
<img src="docs/screenshots/app-notes.jpg" width="19%" alt="笔记"/>
<img src="docs/screenshots/app-todo.jpg" width="19%" alt="待办"/>
<img src="docs/screenshots/app-focus.jpg" width="19%" alt="番茄钟"/>
<img src="docs/screenshots/app-widget.jpg" width="19%" alt="桌面小组件"/>
<img src="docs/screenshots/app-ai-chat.jpg" width="19%" alt="AI 助手"/>
</div>

<div align="center">
<img src="docs/screenshots/web-app.jpg" width="49%" alt="Web 端"/>
<img src="docs/screenshots/admin-screen.jpg" width="49%" alt="管理后台 · 运营大屏"/>
<p><sub>左：Vue 3 用户 Web 端；右：管理后台运营大屏（活跃趋势 / 渠道分布 / 页面热度 / 模型用量）</sub></p>
</div>

## 🏗️ 技术架构

```mermaid
flowchart LR
    subgraph clients["客户端"]
        A["📱 Flutter App<br/>(Android · 多 flavor)"]
        B["🖥 Vue 3 用户 Web"]
    end
    subgraph adminc["管理端"]
        C["🛠 Vue 3 管理后台<br/>(admin / ops 可写<br/>analyst / support / finance 只读)"]
    end
    subgraph server["服务端"]
        D["FastAPI 统一后端<br/>JWT · PBKDF2 · 注册码<br/>设备会话 · Token 计量 · 审计日志"]
        E["Agent Runtime<br/>沙箱工具执行 · SSE 流式"]
        DB[("PostgreSQL 16")]
        LLM["🔮 LLM 上游<br/>可配置多家"]
    end
    A --> D
    B --> D
    C --> D
    D --> DB
    D --> E --> LLM
    E --> D
```

- 后端：FastAPI + SQLModel + PostgreSQL 16，注册码体系、设备会话、Token 计量、审计日志
- 移动端：Flutter 多 flavor（stable / beta / dev / vivo）
- 管理后台：Vue 3 + Naive UI，内置角色体系——写接口对只读角色一律 403
- 数据与埋点：页面 / 动作 / 指令 / 崩溃四类事件全链路上报，运营大屏实时看活跃趋势、留存队列、转化漏斗、页面热度与 Token 成本——每一条数据都来自真实使用

## 🤝 Agent 接入（Skill）

MolePlan 官方 Agent Skill（薄壳，v5.4.0，MIT）：让 **ZCode / Claude Code 等 Agent 直接读写你的校园数据**——不是聊天套壳，是真实工具调用。

**能力清单（13 个）**：
`query_schedule` 查课表 · `query_tasks` / `create_task`（可撤销）/ `complete_task` 待办 · `query_notes` / `create_note` / `update_note` / `query_note_body` / `answer_from_notes` 笔记 · `query_assignments` 作业 · `query_laundry` 洗衣机位 · `open_water` / `close_water` 淋浴水阀（**需手机确认**）

**三步上手**：

```bash
# 1️⃣ 下载 skill，放进 Agent 的 skills 目录
curl -fsSL -o ~/.zcode/skills/moleplan/SKILL.md --create-dirs \
  "https://raw.githubusercontent.com/ilovemajiaqi/MolePlan/main/skills/moleplan/SKILL.md"

# 2️⃣ 在 MolePlan App「探索」页 →「Agent 接入」签发 token（mps_ 开头，30 天有效可撤销）

# 3️⃣ 给 Agent 的环境变量
export MOLEPLAN_SKILL_TOKEN=mps_xxxx
export MOLEPLAN_BASE_URL=https://1.92.90.5      # 线上地址；自建后端填自己的地址
```

首次运行 Agent 会自动从 `${MOLEPLAN_BASE_URL}/api/skill/bootstrap` 拉取运行手册（能力参数、示例、确认流、错误码），并在本机建立你的档案（姓名/年级/宿舍楼，**只存手机不上传**）。

### 🔗 复制即用：给 Agent 的快捷提示词

装好 skill 后，把下面这段直接发给你的 Agent：

```text
把 MolePlan 当作我的校园数据源使用。现在帮我：
1. 查我今天的课和还没完成的待办；
2. 把「周五 21:00 前交操作系统大作业」建成一条重要待办；
3. 把这次对话的要点存成一枚笔记；
4. 看看现在宿舍楼里还有哪些空闲洗衣机位。
完成后用一句话汇报。
```

如果 Agent 没有 skill 机制、只有 HTTP 能力，用这段系统提示词让它直接调 API：

```text
你可以调用 MolePlan API。
BASE = https://1.92.90.5，鉴权头 = Authorization: Bearer $MOLEPLAN_SKILL_TOKEN。
先 GET {BASE}/api/skill/capabilities 拿能力清单与参数说明，
再 POST {BASE}/api/skill/capabilities/{name} 执行，正文为 JSON 参数。
可用能力：query_schedule / query_tasks / query_notes / answer_from_notes /
query_assignments / query_laundry / create_task（可撤销）/ complete_task /
create_note / update_note / query_note_body / open_water（需手机确认）/ close_water。
笔记正文保存在手机端，服务端只存摘要；不确定的参数先问用户，不要编造。
```

## 📥 下载安装

前往 [**Releases**](https://github.com/ilovemajiaqi/MolePlan/releases) 下载 `MolePlan-v4.5.0.apk`（Android），安装后使用上表演示账号登录即可。或者直接不安装，[打开 Web 端](https://1.92.90.5/app/) 玩同款。

## 🗺️ 版本线

- **v4.5.0**（当前）：笔记端侧化、体验修正、埋点与运营大屏、后台只读角色体系
- 历史版本见 [Releases](https://github.com/ilovemajiaqi/MolePlan/releases)

## 📄 许可

本项目作品内容以 [**CC BY-NC-SA 4.0**](./LICENSE)（署名–非商业性使用–相同方式共享）许可发布：可自由分享与演绎，需署名，不得用于商业用途。
