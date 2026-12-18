# 分子计划 MolePlan

> 大学生的校园学习助手 —— 课表 · 笔记 · 番茄钟 · AI 助手 · 洗衣机位

**MolePlan（分子计划）** 是一款面向大学生的校园学习助手。一句话：把课表、待办、笔记、番茄钟和 AI 助手装进一个 App，再用一个数据后台把它们管起来。

A campus study assistant for college students: schedule, notes, pomodoro, AI agent and an admin console. Online demo accounts are provided below — try it without installing anything.

## 在线体验（含演示账号）

| 端 | 入口 | 演示账号 | 密码 | 说明 |
|---|---|---|---|---|
| **Web 端** | <https://1.92.90.5/app/> | `15628718177` | `6250dfbff670670c30a025660658457b` | 普通用户视角，课表/待办/笔记/番茄钟全部可用 |
| **App 端** | [Releases 下载 v4.5.0](https://github.com/ilovemajiaqi/MolePlan/releases/latest) | 同上 | 同上 | 同一账号体系，扫码或手机号登录即可 |
| **管理后台** | <https://1.92.90.5/admin/> | `demo_viewer` | `ViewOnly@2026` | **只读**账号（analyst 角色）：可浏览概览/用户/设备/运营分析，任何修改操作会被后端拒绝（403） |

> 演示数据（312 个虚拟校内用户的课表、作息、笔记、番茄钟与埋点）由服务端内置的日更程序持续生成，行为节奏贴近真实校园产品。请不要在演示账号存放个人数据。

## App 下载

前往 [Releases](https://github.com/ilovemajiaqi/MolePlan/releases) 下载 Android 安装包（`.apk`），安装后使用上表演示账号登录。

## 功能一览

- 📅 **课表**：教务系统直连导入或手动排课，周视图 / 学期管理 / 单周节次
- 📝 **笔记**：端侧存储优先（正文保存在手机，服务端仅同步摘要），AI 总结、图片附件、收藏与日记
- ✅ **待办**：任务清单、计划任务同步、作业提醒
- ⏱ **番茄钟**：专注记录与统计
- 🤖 **AI 助手**：基于课表/笔记/待办的真实工具调用（查日程、答笔记、创建待办、查洗衣位、控制水阀），LLM 代理统一走后端，支持 Token 计量与成本上限
- 🧺 **洗衣机位**：宿舍楼洗衣机占用实时查询
- 📊 **管理后台**：用户 / 设备 / 注册码 / 公告 / 版本中心 / 运营分析 / Token 用量 / 密钥（打码）/ 审计日志

## 技术架构

```
Flutter App (Android/iOS) ─┐
Vue 3 用户 Web ────────────┼─→ FastAPI（统一后端）→ PostgreSQL 16
Vue 3 管理后台 ────────────┤        ├→ Agent Runtime（沙箱工具执行，SSE 流式）
                           ┘        └→ LLM 上游（可配置，支持多家）
```

- 后端：FastAPI + SQLModel + PostgreSQL，JWT + PBKDF2 密码体系，注册码/设备会话/Token 计量/审计日志
- App：Flutter，多 flavor（stable / beta / dev / vivo）
- 管理后台：Vue 3 + Naive UI，内置角色体系（admin / super_admin / ops 为可写；analyst / support / finance 为只读，写接口一律 403）

## 版本

- **v4.5.0**（当前）：笔记端侧化、体验修正、演示数据日更、运营大屏、后台角色体系
- 发布记录见 [Releases](https://github.com/ilovemajiaqi/MolePlan/releases)

## 许可

本项目作品内容以 [**CC BY-NC-SA 4.0**](./LICENSE)（署名-非商业性使用-相同方式共享）许可发布：可自由分享与演绎，需署名，不得用于商业用途。
