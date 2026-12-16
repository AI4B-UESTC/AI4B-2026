# 从 AI4B.html 开始第零轮

将[课堂入口](https://github.com/AI4B-UESTC/AI4B-2026/releases/download/l02-v9/AI4B.html)保存到电脑，使用浏览器打开。将网页留在下载目录，另建空文件夹 AI4B，在 TRAE 中打开并发送网页第零轮的提示词。无需安装 Git、接入超算或自行下载技能。

## 怎样确认成功？

- 项目根目录直接出现 AGENTS.md、00_tasks、01_materials、02_outputs、03_logs。隐藏的 .trae/skills 中有 nature-academic-search 和 nature-ref-verifier。
- 在原浏览器页面点「下一轮」。网页始终独立于工作区，智能体不会另行下载入口。
- 仅第 4 轮在线检索需要 Python 3，不能运行时可读 01_materials/results.txt。

## 如果没有网络或不能下载

等候超过 60 秒就打开网页的「下载与帮助」。可选用[备用 ZIP](https://raw.githubusercontent.com/AI4B-UESTC/AI4B-2026/main/downloads/AI4B_L02_workspace_v9.zip)，校验失败请停止。保留已有项目，解压到新目录。完全离线时直接在原页面选择「离线案例」，使用教师摘记完成一页展示。

SHA-256　`b2510cef827a7dcf8ccac0afa97c53ae5a1ba1d4fdba278595ca438b25698d37`

## 第零轮备用提示词

```text
请初始化当前 AI4B 项目。先确认目录为空。目录非空时只检查缺项并告诉我，不修改、不覆盖。
下载 https://raw.githubusercontent.com/AI4B-UESTC/AI4B-2026/main/downloads/AI4B_L02_workspace_v9.zip
核对 SHA-256，失败就停止。
b2510cef827a7dcf8ccac0afa97c53ae5a1ba1d4fdba278595ca438b25698d37
解压全部 32 个文件到当前项目根目录，包含隐藏的 .trae，不增加外层目录。检查 AGENTS.md、00_tasks/02_agent.md、01_materials、02_outputs、03_logs 和 .trae/skills 下 nature-academic-search、nature-ref-verifier 的 SKILL.md 以及检索脚本。检查 Python 3 是否可用。完成后只清理本次下载的临时 ZIP。
读项目规则和任务卡，简述两项技能的用途和下一步。不要运行下载的代码、安装软件或开始检索。
```
