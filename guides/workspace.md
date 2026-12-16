# 第零轮 · 初始化工作区

新建空文件夹 AI4B，在 TRAE 中打开。给智能体发送下方提示词。原有项目和个人记录请保留。

```text
请初始化当前 AI4B 工作区。仅在空目录操作，非空时只检查已有文件，缺项就报告，不覆盖。
下载 https://raw.githubusercontent.com/AI4B-UESTC/AI4B-2026/main/downloads/AI4B_L02_discovery_v8.zip
核对 SHA-256，校验不符就停止。
e9f7390bc4b746822d0a7506ec337f5039ff4210bea166e3d9355d311deb2d10
将 ZIP 全部内容直接解压到当前目录，保留隐藏的 .trae，不再套子目录。核对根目录的 START.html、AGENTS.md、00_tasks、01_materials、02_outputs、03_logs，以及 .trae/skills 下的 nature-academic-search、nature-ref-verifier 和检索脚本。检查 Python 3 是否可用。成功后只删除本次下载的临时 ZIP。
读 AGENTS.md 和 00_tasks/02_agent.md，简述两个技能的用途及下一步。不要安装软件、执行下载的脚本或开始调研。
```

## 验收

- 直接打开 AI4B/START.html。规则在 AGENTS.md，任务在 00_tasks，原始资料在 01_materials，个人成果和记录分别放在 02_outputs 和 03_logs。
- 确认 .trae/skills 下两项技能各自有 SKILL.md，检索脚本位于 nature-academic-search/scripts/academic_search.py。文件存在只能说明文件到位。到第 4 轮再检查实际检索结果。
- 检索用 Python 3 标准库查询 OpenAlex，核查按 DOI 访问 Crossref。不能运行脚本时使用 [8 条预存题录](../workspace/01_materials/results.txt)。

## 无法下载怎么办？

等待 60 秒仍未完成就使用老师发的同名 [v8 压缩包](https://raw.githubusercontent.com/AI4B-UESTC/AI4B-2026/main/downloads/AI4B_L02_discovery_v8.zip)，检查校验值后直接解到一个空目录。用 TRAE 打开能直接看到 START.html 的那层。校验失败请重新获取。若已有 v7 工作区，另开空目录，保留旧材料。不要覆盖个人记录。

[课堂任务卡](../workspace/00_tasks/02_agent.md) · [离线案例](../workspace/01_materials/backup.md)
