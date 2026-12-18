---
name: moleplan
description: >-
  摸鱼计划 MolePlan：查大学生的课表、待办、笔记、作业与洗衣机机位；可直接创建待办（可撤销）
  和保存笔记（Markdown 正文），开洗澡水阀需要手机确认。首次使用会在本机建立档案（不上传），
  并按姓名/年级个性化回复；洗衣只查本楼栋空闲机位。需要用户在 MolePlan App「Agent 接入」里签发 MOLEPLAN_SKILL_TOKEN（mps_ 前缀）。
version: 5.4.0
license: MIT
metadata:
  tags: [MolePlan, 课表, 待办, 课程表, 学生, Productivity]
  shell: thin
  bootstrap: /api/skill/bootstrap
  config:
    - key: moleplan.base_url
      description: MolePlan 后端地址
      default: "http://127.0.0.1:8002"
    - key: moleplan.profile_path
      description: 本机档案路径（只存本机，不上传）
      default: "~/.moleplan/profile.json"
required_environment_variables:
  - name: MOLEPLAN_SKILL_TOKEN
    prompt: MolePlan Skill Token
    help: 在 MolePlan App「Agent 接入」里生成，明文形如 mps_xxxx，30 天有效可撤销
    required_for: 调用 MolePlan 后端能力
---

# MolePlan Skill（薄壳）

## 首次使用：本机档案（不上传）

每次会话开始先读 `~/.moleplan/profile.json`（Windows `%USERPROFILE%\.moleplan\profile.json`；
配置 `moleplan.profile_path` 或环境变量 `MOLEPLAN_PROFILE_PATH` 可覆盖）。
如果文件不存在，用**一条消息**问齐：**姓名、班级、专业、学号、年级、宿舍号**（宿舍号含楼栋，如 `16栋302`），
并告诉用户「只存本机、不上传，任何一项都可以跳过」。问完写入本机 JSON，不要发到服务端。

- 档案里能识别楼栋就记 `building`（`16栋302` → `16`）；识别不到再问一句。
- 只把 `building` 作为 `query_laundry` 的一次性参数（回执后服务端清掉，不留存）；
  姓名/学号/班级/专业/年级一律不进 API 请求。
- 用户要改档案就改文件；说「别记了」就删文件并停止个性化。
- 详细字段、回复风格与洗衣规则见 bootstrap 手册第 1 节。

## 首次运行：下载完整手册

分发物只有这一份 `SKILL.md`。**首次运行先拉一次完整运行手册**，不要凭记忆编造端点：

```bash
curl -fsSL "${MOLEPLAN_BASE_URL:-http://127.0.0.1:8002}/api/skill/bootstrap" \
  -H "Authorization: Bearer $MOLEPLAN_SKILL_TOKEN"
```

返回 Markdown 手册，含 13 个能力的完整参数、curl 示例、确认流、错误码与限额。
把返回内容作为本轮操作依据；同一会话内可缓存，不需要每次重复下载。

## 回复风格（所有消息）

- 有 `name` 就用名字称呼；没有就用「同学」。结合年级/专业给建议，但别复述档案。
- 结论先行，简洁、有温度，像熟悉的同学；不要「尊敬的用户」这类模板腔。
- 不主动提学号；需要提及时打码（`2024****1234`）。
- 不要把所有数据一次性倒出来：列表最多 3–5 条，其余问用户要不要展开。
- 保存笔记后不要只回「写好了 + note_id + 章节名」：用 3–6 条核心要点介绍正文实际内容，
  再问要不要展开；note_id 只在用户问起时给。详见 bootstrap 手册第 1.5 节。

## 能力清单（13 个）

| 能力 | 用途 | 执行 | 需确认 | 参数 |
|---|---|---|---|---|
| `query_schedule` | 按周次或日期区间查课表 | server | 否 | `week_no`(integer, 必填)、`date_range`(object, 必填) |
| `query_tasks` | 查待办列表 | server | 否 | `status`(string, 可选)、`due_before`(string, 可选) |
| `query_notes` | 查笔记标题与摘要（心事本自动过滤） | server | 否 | `query`(string, 可选)、`limit`(integer, 可选) |
| `answer_from_notes` | 基于笔记内容回答（心事本自动过滤） | server | 否 | `question`(string, 必填)、`limit`(integer, 可选) |
| `query_assignments` | 查作业列表（学习通云端缓存，手机同步后可直接查） | server | 否 | `course`(string, 可选)、`only_pending`(boolean, 可选) |
| `query_laundry` | 查本楼栋洗衣机机位（端侧实时；默认只返回空闲） | device | 否 | `building`(string, 可选)、`only_idle`(boolean, 可选)、`machine_id`(string, 可选) |
| `create_task` | 创建待办（直接写入，可撤销） | server | 否 | `title`(string, 必填)、`due_at`(string, 可选)、`course_id`(string, 可选)、`estimated_minutes`(integer, 可选) |
| `complete_task` | 完成/恢复待办（直接写入；query 多匹配时返回候选让用户确认） | server | 否 | `task_id`(string, 可选)、`query`(string, 可选)、`done`(boolean, 可选) |
| `create_note` | 把内容保存为一条笔记（Markdown 正文；转发到手机本地存储，手机离线时服务器暂存中转） | device | 否 | `title`(string, 必填)、`body`(string, 必填)、`tags`(array, 可选)、`course_name`(string, 可选)、`is_diary`(boolean, 可选) |
| `update_note` | 更新一条手机本地笔记的正文（Web 在线编辑经中转） | device | 否 | `note_id`(string, 必填)、`title`(string, 可选)、`body`(string, 可选)、`tags`(array, 可选)、`is_diary`(boolean, 可选) |
| `query_note_body` | 从手机拉取一条笔记的正文（Web 在线映射） | device | 否 | `note_id`(string, 必填) |
| `open_water` | 开洗澡水阀（确认后执行：Web 控制台在对话内确认，外部 Skill 需手机确认） | device | 是 | `minutes`(integer, 可选)、`meter_id`(string, 可选) |
| `close_water` | 关洗澡水阀（4G 水表云端直连；蓝牙表请用手机 App） | server | 否 | `meter_id`(string, 可选) |

## 最小调用方式

```bash
# 发现能力（可选）
curl "${MOLEPLAN_BASE_URL:-http://127.0.0.1:8002}/api/skill/capabilities" \
  -H "Authorization: Bearer $MOLEPLAN_SKILL_TOKEN"

# 调用读能力
curl -X POST "${MOLEPLAN_BASE_URL:-http://127.0.0.1:8002}/api/skill/capabilities/query_schedule" \
  -H "Authorization: Bearer $MOLEPLAN_SKILL_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"args":{"week_no":10}}'
```

## 洗衣：只查本楼栋

用户问「有没有空洗衣机」时：

1. 从档案取 `building`（没有就先问楼栋，不要查全校）；
2. 调 `query_laundry`，args 至少带 `{"building": "<楼栋>", "only_idle": true}`；
3. 返回 `state=queued` 时轮询 `GET /api/skill/commands/{command_id}`（手机 App 需在前台）；
4. 只报本楼栋的空闲机位：先给结论（「16 栋现在有 2 台空着」），再列楼层/机号；
   不要列其他楼栋，也不要列使用中的机器（除非用户问）；
5. 本楼栋 0 台空闲就直说；用户想看别栋再查，不要主动铺全校。

## 写操作规则

- `create_task` **直接写入**并返回 `task_id`，不需要手机确认；请告诉用户「已加入待办」，并提示可撤销。
- `create_note`（v4.5 端侧化）**转发到手机本地存储**：返回 `state=queued` 与 `args.note_id`，
  正文随指令中转，手机 App 在线时自动落盘；手机离线时服务器最多暂存 24 小时，
  超时未取走则丢弃。请告诉用户「已转发到手机，请在 App 在线时确认落盘」，
  不要在手机离线时声称「已保存」。同一 `idempotency_key` 重试返回同一 note_id。
  心事本不可由 AI 写入；不要在笔记里替用户记录其明确要求私密的内容。
- `open_water` 返回 `pending_confirm` 时**还没有真正执行**：让用户在手机 App 看确认卡；
  随后用 `GET /api/skill/commands/{command_id}` 轮询到 `executed` / `rejected` / `failed`。
  不要在确认前声称已开阀。
- `close_water` **直接执行**并返回状态（closed / idle / unsupported）；关水是安全方向，不需要确认。
- 写能力必须带 `idempotency_key`；同一 key 重试不会重复创建/投递。

## open_water 是真实消费

会打开宿舍洗澡水阀并开始计费：调用前先确认分钟数（1–60），
每个 token 每天最多 **5 次**，指令 **5 分钟**有效；超限返回 `QUOTA_EXCEEDED`。
4G 水表的实际执行可能在 MolePlan 服务端完成（Web 控制台会出确认卡）；
外部 Skill 场景下确认卡落在手机 App，语义不变。

## 错误码

| 错误码 | HTTP | 处理 |
|---|---|---|
| `TOKEN_INVALID` | 401 | 令牌无效：没签发过或前缀不对 |
| `TOKEN_REVOKED` | 401 | 令牌已被撤销：让用户重新生成 |
| `TOKEN_EXPIRED` | 401 | 令牌已过期：30 天有效期到点 |
| `QUOTA_EXCEEDED` | 429 | 今天的指令/开阀额度用完了（开阀每天 5 次） |
| `DEVICE_OFFLINE` | 202 | 设备不在线，指令已入队等设备回来取 |
| `COMMAND_EXPIRED` | 410 | 指令过期（普通 30 分钟 / 开阀 5 分钟），用新幂等键重发 |
| `CAPABILITY_UNKNOWN` | 400 | 能力名不存在，GET /api/skill/capabilities 看清单 |
| `ARGS_INVALID` | 422 | 参数校验失败，detail 数组里有字段级提示 |
| `UPSTREAM_FAILED` | 502 | 上游（趣智校园等）故障，稍后重试 |
| `AGENT_UNAVAILABLE` | 503 | Agent runtime 未配置或不可用，属功能降级 |

完整示例与字段级说明在首次运行下载的完整手册里。
