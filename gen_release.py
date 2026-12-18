# -*- coding: utf-8 -*-
"""生成 v4.5.0 Release 的 body JSON（避免 shell 反引号转义问题）。"""
import json
import pathlib

body = "# 分子计划 MolePlan v4.5.0\n\n首个公开发布版本。\n\n## 亮点\n- 📝 **笔记端侧化**：笔记正文保存在手机本地，服务端只同步摘要，隐私优先\n- 🤖 **AI 助手**：真实工具调用（查课表/待办/笔记、查洗衣机位、创建待办），SSE 流式回复，Token 计量\n- 🧺 **洗衣机位查询**：宿舍楼实时占用\n- 📊 **管理后台**：运营大屏、版本中心、Token 用量、角色体系（含只读角色）\n- 🌙 **演示数据日更**：312 个虚拟校园用户的课表/作息/笔记按真实节奏持续生成\n\n## 在线体验\n| 端 | 入口 | 账号 | 密码 |\n|---|---|---|---|\n| Web 端 | https://1.92.90.5/app/ | 15628718177 | 6250dfbff670670c30a025660658457b |\n| 管理后台（只读） | https://1.92.90.5/admin/ | demo_viewer | ViewOnly@2026 |\n\n## 下载\n- APK：资产 `MolePlan-v4.5.0.apk`（Android）\n- 演示账号详见 [README](https://github.com/ilovemajiaqi/MolePlan#在线体验含演示账号)\n"

out = pathlib.Path(r"D:/02_开发/huaweiaikaifa/_scratch/moleplan-oss/_release.json")
out.write_text(json.dumps({"tag_name": "v4.5.0", "name": "MolePlan v4.5.0", "body": body, "draft": False, "prerelease": False}, ensure_ascii=False), encoding="utf-8")
print("json ok:", out)
