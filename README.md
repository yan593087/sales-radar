# 销售雷达云端小机器人

一个跑在 GitHub 云端的小机器人：工作日早上 8:30（北京时间）自动检查几个指定开源项目的最新动态，生成一页报告存进本仓库。全程不需要电脑开机，手机打开 GitHub App 就能看结果。

## 它盯什么

- `anomalyco/opencode` —— 开源 AI 编程助手
- `n8n-io/n8n` —— 自动化工作流平台
- `tangency-labs/fieldcraft` —— 结构 / 热量 / 流体建模
- `codecrafters-io/build-your-own-x` —— 自己动手造技术的教程菜单

想加减盯的项目，改 `scripts/radar.py` 里的 `WATCHLIST` 就行。

## 怎么看结果

- 最新一期：`LATEST.md`
- 历史报告：`reports/` 文件夹，按日期存档

## 怎么手动跑一次

手机 GitHub App 或浏览器打开本仓库 → **Actions** 页签 → **Daily Sales Radar** → **Run workflow**。跑完刷新仓库，`LATEST.md` 就是新报告。

## 原理（一句话版）

`.github/workflows/daily-radar.yml` 是机器人的排班表（工作日 8:30 自动上班），`scripts/radar.py` 是它干活的步骤（查项目动态、写报告），干完自动提交存档。

## 安全约定

本仓库为私有仓库。客户名单、电话、公司内部资料、密码和密钥永远不放进任何仓库，公开仓库更不行。
