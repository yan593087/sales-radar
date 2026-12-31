#!/usr/bin/env python3
"""销售雷达：检查指定 GitHub 项目的最新动态，生成一页中文报告。

只用 Python 标准库，不需要安装任何东西。
在 GitHub Actions 里运行时会用 GITHUB_TOKEN 提高 API 限额；
本地直接跑也可以（无 token 时限额较低，但查几个项目足够）。
"""

import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

# 想盯的项目在这里加减，格式是 "作者/仓库名"
WATCHLIST = [
    ("anomalyco/opencode", "开源 AI 编程助手"),
    ("n8n-io/n8n", "自动化工作流平台"),
    ("tangency-labs/fieldcraft", "结构 / 热量 / 流体建模"),
    ("codecrafters-io/build-your-own-x", "自己动手造技术的教程菜单"),
    ("AstrBotDevs/AstrBot", "把 AI 智能体接进微信/QQ/飞书的开源平台"),
    ("browser-use/browser-use", "AI 自己开浏览器上网干活"),
    ("crewAIInc/crewAI", "多智能体组队干活框架"),
    ("Roboparty/roboto_origin", "全开源手搓人形机器人（萝博头）"),
    ("unitreerobotics/xr_teleoperate", "宇树人形机器人 XR 遥操作"),
    ("ccch1mneyyy/dsh-go", "手机端 AI 智能体 App（等 iPhone 可直接装的版本）"),
]

BEIJING = timezone(timedelta(hours=8))


def fetch(path):
    """请求 GitHub API，返回解析后的 JSON；404 时返回 None。"""
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "sales-radar",
        },
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def fmt_date(iso):
    if not iso:
        return "未知"
    return iso[:10]


def main():
    today = datetime.now(BEIJING).strftime("%Y-%m-%d")
    lines = [f"# 销售雷达 · {today}", ""]
    lines.append("云端小机器人自动生成。盯的是下面几个开源项目的最新动态。")
    lines.append("")

    for repo, note in WATCHLIST:
        info = fetch(f"/repos/{repo}")
        release = fetch(f"/repos/{repo}/releases/latest")
        lines.append(f"## [{repo}](https://github.com/{repo})")
        lines.append(f"- 这是什么：{note}")
        if info:
            lines.append(f"- 星标：{info.get('stargazers_count', '?')}")
            lines.append(f"- 最近一次代码更新：{fmt_date(info.get('pushed_at'))}")
        else:
            lines.append("- 仓库信息：没查到（可能改名或删除了）")
        if release:
            tag = release.get("tag_name", "?")
            when = fmt_date(release.get("published_at"))
            url = release.get("html_url", "")
            lines.append(f"- 最新正式版：{tag}（{when}）{url}")
        else:
            lines.append("- 最新正式版：暂无正式发布，看上面的代码更新日期")
        lines.append("")

    lines.append("---")
    lines.append("说明：星标和日期来自 GitHub 公开数据；有没有新版以最新正式版日期为准。")

    report = "\n".join(lines) + "\n"
    os.makedirs("reports", exist_ok=True)
    with open(f"reports/{today}.md", "w", encoding="utf-8") as f:
        f.write(report)
    with open("LATEST.md", "w", encoding="utf-8") as f:
        f.write(report)
    print(report)


if __name__ == "__main__":
    main()
