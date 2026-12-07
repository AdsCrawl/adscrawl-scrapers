# AdsCrawl Scrapers

由 AdsCrawl 维护的 Python 爬虫示例集，使用 [AdsCrawl Python SDK](https://github.com/AdsCrawl/adscrawl-python)，覆盖 81 个站点。
包含商品、搜索、评论、房产、航班等数据提取。完整目录见 [英文 README](README.md)。

## 定价

价格更新日期为 2026 年 12 月 7 日。AdsCrawl 爬虫示例可免费下载。在线运行使用你的 AdsCrawl 账户额度。一个脚本可能打开多个浏览器会话或抓取多页数据，费用取决于实际调用。

| AdsCrawl 套餐 | 价格（美元） | 包含额度 |
| --- | ---: | ---: |
| Free | $0 | 每个账户一次性获得 500 credits |
| Hobby | ~~$12/月~~ **$9/月** | 每月 10,000 credits |
| Starter | ~~$69/月~~ **$49/月** | 每月 100,000 credits |
| Pro | ~~$239/月~~ **$199/月** | 每月 500,000 credits |

划线为原月价，加粗为当前优惠月价：Hobby 省 25%、Starter 约省 29%、Pro 约省 17%。

基础获取每页 1 积分，渲染提取每页 5 积分，视口截图每张 5 积分，全页截图每张 10 积分，标准模板每任务 10 积分。托管任务预留积分后按交付结算，平台失败未交付时释放预留，约定内重试与内部 CDP 不重复收费。Remote CDP 每分钟 2 积分，Cloud Browser 每分钟 20 积分，按实例从就绪到停止并释放资源向上取整。标准动态代理已包含；所有 API Key 共享账号并发，Cloud 使用独立运行池。实际用量可在控制台的 Billing & Usage 查看。[官方定价](https://www.adscrawl.net/pricing/) · [计费规则](https://docs.adscrawl.net/zh/credits-and-limits)

## 限制

- 共用客户端默认最多同时打开两个浏览器会话。首次运行可设置 `ADSCRAWL_CONCURRENCY=1`。Free 包含一个 API Key、两个 API / 临时 CDP 共享执行名额及一个独立 Cloud 运行名额；所有 Key 共享账号上限，HTTP 429 可能表示触发了频率或会话限制。
- 请求默认走美国线路，站点显式设置的 `countryCode` 优先。使用自定义代理时请省略国家参数。
- 登录要求、验证页、地区和页面结构都会影响抓取。2026 年 10 月 27 日的全站实测覆盖 81 个站点，其中 15 个整套通过、11 个部分通过、55 个未通过。[逐站结果与证据](docs/live-verification/2026-10-27.md)

## 快速开始

在 macOS 或 Linux 终端使用 Python 3.10 或更新版本，从仓库根目录安装依赖。Chromium 由 AdsCrawl 在远程运行。

```bash
git clone https://github.com/AdsCrawl/adscrawl-scrapers.git
cd adscrawl-scrapers
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

如需离线检查，可在根目录运行 `python scripts/check_catalog.py`。如需抓取真实数据，到 [AdsCrawl 控制台](https://app.adscrawl.net/dashboard/keys/)创建密钥，替换下面的占位符。这个示例读取美国 App Store 中的一个应用，打印应用 ID 和名称。

```bash
export ADSCRAWL_API_KEY="你的_ADSCRAWL_API_KEY"
export ADSCRAWL_DEFAULT_COUNTRY=US
export ADSCRAWL_CONCURRENCY=1
(cd app-store-scraper && python - <<'PY'
from adscrawl_scrapers import run
from app_store import scrape_app_metadata

app = run(scrape_app_metadata("6448311069", country="us"))
print(app["appId"], app["title"])
PY
)
```

2026 年 11 月 6 日的美国线路实测输出 `6448311069 ChatGPT`，名称取自在线详情页。[App Store 爬虫](app-store-scraper/)

## SDK 工作方式

- 通过官方 SDK 创建和关闭 CDP 会话，Playwright 负责导航、点击、滚动和 XHR 捕获。
- POST/JSON 请求也在远程浏览器中执行；命名会话在同一次站点操作中保留 Cookie 和浏览器状态。
- 每个站点包含独立的分页、解析逻辑和运行示例。
- Air France 使用同步 SDK；Google AI Mode 改为 AdsCrawl DOM 字段提取，可通过环境变量调整选择器。
- 所有新提交使用 `AdsCrawl <support@adscrawl.net>`。

## 验证状态

**最新失败项复测：2026-11-11。** [逐站报告](docs/live-verification/2026-11-11.md)和
[可供 AI 读取的 JSON](docs/live-verification/2026-11-11.json)记录了历史失败、部分通过站点的
修复、已完成用例和剩余访问限制。DHL 按用户要求不再继续测试。
解析器修复或离线 CI 通过，不等于所有在线功能都通过。
本轮 66 站：**4 个整套通过、15 个部分通过、43 个未通过、3 个限时内未完成，DHL 跳过**。
此前整套通过的 15 个站点不在本轮复测范围内。

以下为更早的验证记录：

> 2026-11-03（Asia/Shanghai）用 PR #1 的验收脚本复测，默认美国线路，每轮不重试（`--reruns=0`），并发为 1。离线测试 47/47、目录检查 81/81 通过。在线烟雾测试通过（渲染后的 HTML、JSON POST、会话清理）。在线套件通过的是 **bing**（第二次 2/2，走代码里写死的英国线路）、**shopify**（5/5），以及提交 `3f7a7b4` 的 **chatgpt**（美国线路、未设置 `ADSCRAWL_CHATGPT_COUNTRY`，1/1，70.17 秒，退出码 0）。同一天更早的 ChatGPT 尝试没有通过：第一次复测 0/1（超时或空回答）；`ddd17ac` 先是 `ERR_TUNNEL_CONNECTION_FAILED` 再是 `ACTION_FAILED`；`ef4cc2b` 返回了导航和免责声明。其余站点本轮没有重测。上一次全站审计仍是 [2026-10-27 报告](docs/live-verification/2026-10-27.md)（15 个整套通过、11 个部分通过、55 个未通过）。这些结果只说明当天目标网站的表现。

`scripts/live_test.py` 在 `ADSCRAWL_DEFAULT_COUNTRY` 为空时设为 `US`。站点自己的 `countryCode` 会覆盖该默认值。Bing 的 `BASE_CONFIG` 写死 `countryCode` 为 `GB`，所以两次 Bing 都走英国线路，而不是这次的美国默认值。第一次 Bing 为 1 通过 / 1 失败（分页导航错误），第二次为 2/2。

| 本次复测（2026-11-03） | 结果 |
| --- | --- |
| `scripts/smoke.py` | 通过，退出码 0：渲染 HTML、JSON POST、会话清理 |
| [bing](bing-scraper/) | 第二次 2/2，内置英国线路。第一次 1/2，分页导航错误 |
| [shopify](shopify-scraper/) | 5/5 通过 |
| [chatgpt](chatgpt-scraper/) | 两轮都是 0/1：超时或空回答。未通过 |
| [chatgpt](chatgpt-scraper/) `ddd17ac` | 美国线路未通过。第一次 `ERR_TUNNEL_CONNECTION_FAILED`（约 15 秒）。第二次 `ACTION_FAILED`（约 83 秒）。回答提取没有跑到 |
| [chatgpt](chatgpt-scraper/) `2669477` | 未通过。美国访客页已经显示 “The capital of France is Paris.”，约 85 秒后 `ACTION_FAILED`，回答没有返回 |
| [chatgpt](chatgpt-scraper/) `ef4cc2b` | 未通过。约 35 秒后退出码 1。`scrape_conversation` 记录了成功，随后 `assert "Paris" in result` 失败。返回的是导航和免责声明，不是助手回答。没有 `ScrapeError` |
| [chatgpt](chatgpt-scraper/) `3f7a7b4` | 通过。美国线路，未设置 `ADSCRAWL_CHATGPT_COUNTRY`。`test_scrape_conversation` 通过，1 项用时 70.17 秒，退出码 0。没有 `EMPTY_ANSWER`、`ACTION_FAILED`、`TIMEOUT` 或 `ERR_*` |

本次设置：`ADSCRAWL_DEFAULT_COUNTRY=US`，`ADSCRAWL_CONCURRENCY=1`，`--reruns=0`。

随后在 2026-11-03 对提交 `ddd17ac` 做了美国线路复测，ChatGPT 仍未通过。`scripts/smoke.py` 仍然通过，普通站点可以打开。`chatgpt-scraper` 第一次约 15 秒、退出码 1，错误是 `ScrapeError` `ERR_TUNNEL_CONNECTION_FAILED`。第二次约 83 秒、退出码 1，错误是 `ScrapeError` `ACTION_FAILED`。直接打开 chatgpt.com 也会遇到同一隧道错误，或是没有聊天界面的空白页。没有出现 `EMPTY_ANSWER`。回答提取逻辑没有跑到，因此不能算在线验证通过。

提交 `2669477` 又在同一美国线路复测。chatgpt.com 打开了，访客页 `https://chatgpt.com/uc/...` 已经显示 “The capital of France is Paris.”。`SELECTED_SCRAPER=chatgpt-scraper` 仍在约 85 秒后以 `ACTION_FAILED` 退出，回答没有返回。之后的提取改动会读取已经出现在页面上的回复（包括没有 assistant 角色属性的 `/uc/` 页面）。

提交 `ef4cc2b` 在美国线路、未设置 `ADSCRAWL_CHATGPT_COUNTRY` 的情况下复测。约 35 秒后退出码 1。没有 `ERR_*`、`TIMEOUT` 或 `ACTION_FAILED`。`scrape_conversation` 记录了成功，断言 `assert "Paris" in result` 失败。返回内容只有界面文字：`ChatGPT is AI and can make mistakes. ChatGPT New chat Images Plugins See plans and pricing Help Deep research Settings`。因为是断言失败而不是 `ScrapeError`，没有新的 `artifacts/scrape-failures` 文件。这次提交之后的提取会拒绝这段导航和免责声明，并等到稳定的助手回答出现。

提交 `3f7a7b4` 在美国线路通过。`ADSCRAWL_DEFAULT_COUNTRY=US`，`ADSCRAWL_CONCURRENCY=1`，未设置 `ADSCRAWL_CHATGPT_COUNTRY`。`SELECTED_SCRAPER=chatgpt-scraper python scripts/live_test.py` 退出码 0。`chatgpt-scraper/test.py::test_scrape_conversation` 通过，1 项用时 70.17 秒。没有 `EMPTY_ANSWER`、`ACTION_FAILED`、`TIMEOUT` 或 `ERR_*`。

`results/` 是历史示例，不是这次复测的输出。
下面的截图来自 2026-10-27 审计。2026-11-03 的 ChatGPT 通过是上面的 `3f7a7b4` 在线测试，不是这张图。

![2026-10-27 审计中的 ChatGPT 回答](docs/live-verification/evidence/chatgpt-answer.png)

<!-- LIVE_VERIFIED_START -->

2026-10-27 整套通过的站点。2026-11-03 只重跑了 Bing、Shopify 和 ChatGPT，其余行仍是 2026-10-27 的结果。

| 爬虫 | 通过的实测用例 |
| --- | --- |
| [app-store](app-store-scraper/) | 2/2 |
| [bing](bing-scraper/) | 2/2 |
| [chatgpt](chatgpt-scraper/) | 1/1 |
| [fashionphile](fashionphile-scraper/) | 2/2 |
| [idealo](idealo-scraper/) | 4/4 |
| [imdb](imdb-scraper/) | 5/5 |
| [imovelweb](imovelweb-scraper/) | 2/2 |
| [reddit](reddit-scraper/) | 4/4 |
| [rightmove](rightmove-scraper/) | 2/2 |
| [shopify](shopify-scraper/) | 5/5 |
| [similarweb](similarweb-scraper/) | 4/4 |
| [ticketmaster](ticketmaster-scraper/) | 2/2 |
| [twitter](twitter-scraper/) | 2/2 |
| [vestiairecollective](vestiairecollective-scraper/) | 2/2 |
| [zillow](zillow-scraper/) | 2/2 |

[查看验证范围、输出数量和限制](docs/live-verification/2026-10-27.md)

<!-- LIVE_VERIFIED_END -->

默认 CI 只做离线验证。2026-11-03 的在线复测只覆盖烟雾测试、Bing、Shopify 和 ChatGPT，不是全站通过。提交 `ddd17ac` 当天又在美国线路复测了 ChatGPT：烟雾测试仍通过，ChatGPT 因 `ERR_TUNNEL_CONNECTION_FAILED`（约 15 秒）和 `ACTION_FAILED`（约 83 秒）失败。回答提取逻辑没有跑到。提交 `2669477` 的复测里，页面已经出现 Paris 回答，约 85 秒后仍是 `ACTION_FAILED`。提交 `ef4cc2b` 约 35 秒后返回了导航和免责声明（`scrape_conversation` 记为成功，`assert "Paris" in result` 失败，没有 `ScrapeError`）。提交 `3f7a7b4` 随后在美国线路、未设置 `ADSCRAWL_CHATGPT_COUNTRY` 的情况下通过：`test_scrape_conversation` 通过，1 项用时 70.17 秒，退出码 0。没有 `EMPTY_ANSWER`、`ACTION_FAILED`、`TIMEOUT` 或 `ERR_*`。
[初始验证记录](docs/VERIFICATION.md)和[2026-10-27 实测报告](docs/live-verification/2026-10-27.md)是更早的全站审计。

```bash
python -m pytest tests -q
python scripts/check_catalog.py
# 以下命令会使用额度。未设置国家时 live_test 默认 US；站点自己的 countryCode 优先。
# Bing 写死 GB，因此不会改走 US。
export ADSCRAWL_API_KEY="你的 API Key"
export ADSCRAWL_DEFAULT_COUNTRY=US
export ADSCRAWL_CONCURRENCY=1
python scripts/smoke.py
SELECTED_SCRAPER=bing-scraper python scripts/live_test.py
SELECTED_SCRAPER=shopify-scraper python scripts/live_test.py
SELECTED_SCRAPER=chatgpt-scraper python scripts/live_test.py
# 未设置 ADSCRAWL_CHATGPT_COUNTRY 时，ChatGPT 固定走 US，不受 ADSCRAWL_DEFAULT_COUNTRY 影响。
# 只改这一站的线路：export ADSCRAWL_CHATGPT_COUNTRY=GB
```

`ERR_*`、`TIMEOUT`、`ACTION_FAILED` 会把打码后的页面 URL、标题和截图写到 `artifacts/scrape-failures/`（已加入 gitignore）。Pytest 失败文本里会带上这三项。不要提交这个目录。

---

采用 [OSL-3.0](LICENSE) 许可证，相关声明见 [NOTICE](NOTICE)。
