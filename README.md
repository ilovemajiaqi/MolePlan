<div align="center">

<img src="docs/logo.png" width="88" alt="MolePlan logo"/>

# 分子计划 MolePlan

**大学生的校园学习助手 —— 课表 · 笔记 · 待办 · 番茄钟 · AI 助手 · 洗衣机位**

[![Release](https://img.shields.io/github/v/release/ilovemajiaqi/MolePlan?style=flat-square&label=%E6%9C%80%E6%96%B0%E7%89%88%E6%9C%AC)](https://github.com/ilovemajiaqi/MolePlan/releases)
[![Platform](https://img.shields.io/badge/%E5%B9%B3%E5%8F%B0-Android_·_Web_·_%E5%90%8E%E5%8F%B0-2EA44F?style=flat-square)](#-在线体验含演示账号)
[![Flutter](https://img.shields.io/badge/Flutter-App-0553B1?style=flat-square&logo=flutter&logoColor=white)](https://flutter.dev)
[![FastAPI](https://img.shields.io/badge/FastAPI-%E5%90%8E%E7%AB%AF-009688?style=flat-square)](https://fastapi.tiangolo.com)
[![Vue3](https://img.shields.io/badge/Vue_3-Web_·_%E7%AE%A1%E7%90%86%E5%90%8E%E5%8F%B0-42B883?style=flat-square&logo=vuedotjs&logoColor=white)](https://vuejs.org)
[![License](https://img.shields.io/badge/License-CC_BY--NC--SA_4.0-lightgrey?style=flat-square)](./LICENSE)

*The campus study assistant for college students: schedule, notes, pomodoro and an AI agent — with an admin console.*

</div>

<img src="docs/hero.jpg" alt="MolePlan 三端预览" width="100%"/>

## 🚀 在线体验（含演示账号）

**无需注册，开箱即用**——线上部署了一个 312 人的虚拟校园，课表 / 笔记 / 番茄钟 / 埋点数据由服务端内置的日更程序按真实校园作息持续生成。

| 端 | 入口 | 演示账号 | 密码 | 权限 |
|---|---|---|---|---|
| **Web 端** | <https://1.92.90.5/app/> | `15628718177` | `6250dfbff670670c30a025660658457b` | 普通用户视角，全部功能可用 |
| **App 端** | [下载 APK](#-下载安装) | 同一账号 | 同上 | 与 Web 端同一账号体系 |
| **管理后台** | <https://1.92.90.5/admin/> | `demo_viewer` | `ViewOnly@2026` | **只读**（analyst 角色）：可浏览概览 / 用户 / 设备 / 运营分析，任何修改操作会被后端拒绝（403），密钥页仅显示打码值 |

> ⚠️ 这是演示环境，请勿在演示账号存放个人数据；后台演示号被刻意限制为只读。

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
- 演示数据：服务端日更程序按 `(seed, 用户, 日历日)` 确定性生成，幂等推进，节奏贴合校园作息

## 📥 下载安装

前往 [**Releases**](https://github.com/ilovemajiaqi/MolePlan/releases) 下载 `MolePlan-v4.5.0.apk`（Android），安装后使用上表演示账号登录即可。或者直接不安装，[打开 Web 端](https://1.92.90.5/app/) 玩同款。

## 🗺️ 版本线

- **v4.5.0**（当前）：笔记端侧化、体验修正、演示数据日更、运营大屏、后台只读角色体系
- 历史版本见 [Releases](https://github.com/ilovemajiaqi/MolePlan/releases)

## 📄 许可

本项目作品内容以 [**CC BY-NC-SA 4.0**](./LICENSE)（署名–非商业性使用–相同方式共享）许可发布：可自由分享与演绎，需署名，不得用于商业用途。
