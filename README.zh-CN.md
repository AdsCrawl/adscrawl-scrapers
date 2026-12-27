![AdsCrawl 使用 Python 采集 81 个网站](docs/assets/scrapers-zh.png)

# AdsCrawl Scrapers

[![Daily live checks](https://github.com/AdsCrawl/adscrawl-scrapers/actions/workflows/live.yml/badge.svg?branch=main)](https://github.com/AdsCrawl/adscrawl-scrapers/actions/workflows/live.yml) [![Offline checks](https://github.com/AdsCrawl/adscrawl-scrapers/actions/workflows/offline.yml/badge.svg?branch=main)](https://github.com/AdsCrawl/adscrawl-scrapers/actions/workflows/offline.yml) &nbsp; [English](README.md) · **简体中文**

使用 [AdsCrawl Python SDK](https://github.com/AdsCrawl/adscrawl-python) 采集商品价格、评论、搜索结果、职位和航班等数据。每个站点都提供解析代码、可运行的示例、样例数据和在线测试。运行前可先在[站点目录](#站点目录)查看最近一次整站测试结果。

[快速开始](#快速开始) · [在线验证](#在线验证) · [定价](#定价) · [限制](#限制) · [API 文档](https://docs.adscrawl.net/zh/) · [获取 API 密钥](https://app.adscrawl.net/dashboard/keys/)

## 快速开始

使用 Python 3.10 或更高版本。在 Bash 中执行以下命令，安装共用模块、AdsCrawl SDK 0.2.x 和测试依赖。浏览器运行在 AdsCrawl 云端，本地无需安装 Chromium。

```bash
git clone https://github.com/AdsCrawl/adscrawl-scrapers.git
cd adscrawl-scrapers
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

### 离线解析一条样例

从仓库根目录运行以下命令，输出为 `123 Example App`。此步骤无需 API 密钥，也不消耗积分。

```bash
(cd app-store-scraper && python - <<'PY'
from app_store import parse_app_metadata
from adscrawl_scrapers import Response

sample = '{"resultCount":1,"results":[{"trackId":123,"trackName":"Example App","price":0}]}'
app = parse_app_metadata(Response("https://itunes.apple.com/lookup", sample), "123", "us")
print(app["appId"], app["title"])
PY
)
```

### 在线获取美国 App Store 应用详情

在[控制台](https://app.adscrawl.net/dashboard/keys/)创建密钥，在终端中替换占位符。请勿将密钥提交到代码仓库。本次调用会消耗积分。

```bash
export ADSCRAWL_API_KEY="YOUR_ADSCRAWL_API_KEY"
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

[12 月 17 日的实测](docs/live-verification/2026-12-17.md)返回了 `6448311069 ChatGPT`。如果创建 CDP 会话时收到 HTTP 404，脚本会通过 AdsCrawl HTML API 读取公开的应用详情页。网页可提取的字段少于 iTunes 查询接口。

## 在线验证

[最新逐项结果](docs/live-verification/latest.md) · [JSON](docs/live-verification/latest.json) · [GitHub Actions](https://github.com/AdsCrawl/adscrawl-scrapers/actions/workflows/live.yml)

| 日期 | 范围 | 结果 |
| --- | --- | --- |
| [2026-12-24 · 复测](docs/live-verification/upstream-2026-12-24.md) | 25 个站点剩余的 48 项 | 上游 48 项均有通过日志。AdsCrawl 默认工作流通过 **3/48**，自定义 SOCKS5 临时 CDP 通过 **2/48**。[逐项数据](docs/live-verification/upstream-2026-12-24.json) |
| [2026-12-24](docs/live-verification/2026-12-24.md) | 37 个站点此前失败的 71 个用例 | **23/71 通过**，43 项访问受限，4 项被目标站限流，1 项未返回搜索数据（G2）。[逐项记录与日志](docs/live-verification/2026-12-24.md#individual-checks) · [JSON](docs/live-verification/2026-12-24.json) |
| [2026-12-17](docs/live-verification/2026-12-17.md) | 美国线路 3 个指定用例 | App Store 详情、Google Play 搜索和详情均通过 HTML 接口验证。搜索 `spotify` 返回 19 个不同的应用。[JSON](docs/live-verification/2026-12-17.json) |
| [2026-11-11](docs/live-verification/2026-11-11.md) | 复测之前失败或部分通过的 66 站 | 4 站通过，15 站部分通过，43 站未通过，3 站未完成，跳过 DHL。[JSON](docs/live-verification/2026-11-11.json) |
| [2026-11-03](docs/live-verification/2026-11-03.md) | 3 个站点的整套测试 | 最后一次运行分别通过 Bing 2/2、Shopify 5/5、ChatGPT 1/1。 |
| [2026-10-27](docs/live-verification/2026-10-27.md) | 全部 81 站 | 15 站通过，11 站部分通过，55 站未通过。[JSON](docs/live-verification/2026-10-27.json) |

**G2 搜索和 Leboncoin 广告详情在两条线路都通过了。** Immowelt 房源详情也在默认工作流通过。其余 45 项中，7 项出现明确的人机验证提示，4 项出现验证过渡页，30 项只返回 401 或 403，4 项返回 429。[逐项报告](docs/live-verification/upstream-2026-12-24.md#individual-checks)区分了明确的人机验证、验证过渡页、HTTP 拒绝和限流。仅凭 403 无法确认出现了验证码。

[12 月 24 日美国线路探测](https://github.com/AdsCrawl/adscrawl-scrapers/actions/runs/51564514246)已确认临时 CDP 可创建会话、打开页面并释放资源。这 71 项中有 19 项在修改前已恢复通过。[对照报告](docs/live-verification/2026-12-24.md#changes-since-the-morning-run)列出了本次新增通过和回退的用例。下方站点目录按各站最近一次完整测试更新。

## 定价

示例可以免费下载。在线运行按账户积分计费，一个脚本可能请求多页或打开多个会话。下表为 2026 年 12 月 17 日核对的美元价格与账户上限，加粗数字为优惠月价。

| 套餐 | 月价 | 积分 | API / CDP 并发 | 云浏览器并发 | 密钥数 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Free | $0 | 一次性 500 | 2 | 1 | 1 |
| Hobby | ~~$12~~ **$9** | 每月 10,000 | 10 | 3 | 3 |
| Starter | ~~$69~~ **$49** | 每月 100,000 | 30 | 8 | 10 |
| Pro | ~~$239~~ **$199** | 每月 500,000 | 80 | 20 | 30 |

- **网页与截图**　基础获取每页 1 积分，渲染提取每页 5 积分。视口截图每张 5 积分，全页截图每张 10 积分。
- **浏览器时长**　Headless Browser（远程 CDP）每分钟 2 积分，Cloud Browser 每分钟 20 积分。从实例就绪到停止释放资源，按实例向上取整到分钟，包含等待时间。通过 CDP 连接 Cloud Browser 只按云浏览器费率计费。
- **托管任务**　标准模板每个任务 10 积分，复杂模板单独报价。任务先预留积分，再按交付结算。平台原因导致未交付约定结果时释放预留。约定内的重试、内部 CDP 和标准动态代理均已包含。

月度积分不结转。详细信息见[官方定价](https://www.adscrawl.net/pricing/)和[计费规则](https://docs.adscrawl.net/zh/credits-and-limits)。

## 限制

- 同一账户下的全部密钥共享 API 和临时 CDP 的并发额度，云浏览器另计。客户端默认并发为 2，首次建议设为 `ADSCRAWL_CONCURRENCY=1`。遇到 HTTP 429 时先检查运行中的会话和频率限制。
- 默认使用美国线路。站点显式指定的地区优先，例如 Bing 使用英国线路。[自定义代理配置](docs/MIGRATION.md#testing-with-a-custom-proxy)会覆盖地区设置，仅使用临时 CDP。代理地址、用户名和密码请分别通过环境变量传入。
- 登录要求、地区限制、验证页和网站改版都可能影响结果。运行前请核对示例参数，仅采集有权访问的数据。

## 运行测试

每次推送和提交拉取请求都会触发[离线检查](.github/workflows/offline.yml)。在本地运行以下命令可以检查解析器、模块导入和目录一致性，无需密钥。

```bash
python -m pytest tests -q
python scripts/check_catalog.py
python scripts/update_catalog.py --check
```

[每日在线实测](https://github.com/AdsCrawl/adscrawl-scrapers/actions/workflows/live.yml)按北京时间每天 08:00 调度，默认使用美国线路。DHL 暂停测试。超时和连接错误最多重试两次，数据校验失败重试一次。若目标站拒绝访问或返回 HTTP 429，该用例会停止重试，等待下一轮实测。创建临时 CDP 会话返回 404 时，兼容的公开页面改用 AdsCrawl HTML 或 SPA 接口，依赖会话的用例记为受阻。部分公开页面还支持[连接失败时使用 HTML 或 SPA](docs/MIGRATION.md#december-24-2026-update)。不会启用 Cloud Browser。

在 Actions 中选择 **Run workflow**，输入 `all`、`google-play,amazon` 或 `cdp`。整站运行自动更新下方的通过数、用例总数和报告链接。指定 `tests` 只生成本次运行摘要。在线测试和重试会消耗积分。也可在本机设置密钥后运行 `SELECTED_SCRAPER=google-play-scraper python scripts/live_test.py`。请勿公开 `artifacts/scrape-failures/` 中的网页内容。

[请求与会话机制](docs/MIGRATION.md) · [共用客户端](src/adscrawl_scrapers/runtime.py) · [函数目录](docs/catalog.json) · [AI 引用索引](llms.txt)

## 站点目录

每行显示**最近一次已公布的整站测试结果**。点击日期查看报告。上方的单项测试不会覆盖整站结果。部分通过表示仅部分用例成功，未完成表示测试提前结束。点击采集内容可查看 `results/` 中的历史样例，实测结果以对应日期的报告为准。

<!-- CATALOG:START -->

**21 通过 · 29 部分通过 · 1 跳过 · 30 未通过**

最近整站实测共通过 103/215 个用例 · [逐项报告](docs/live-verification/latest.md) · [JSON](docs/live-verification/latest.json)

| 站点 | 采集内容 | 代码 | 整站结果 | 报告日期 |
| --- | --- | --- | --- | --- |
| [App Store](app-store-scraper/) | [应用与评论](app-store-scraper/results/) | [源码](app-store-scraper/app_store.py) · [示例](app-store-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 2/2](docs/live-verification/latest.md#app-store-scraper) | [2026-12-27](docs/live-verification/latest.md#app-store-scraper) |
| [AutoScout24](autoscout24-scraper/) | [车辆信息](autoscout24-scraper/results/) | [源码](autoscout24-scraper/autoscout24.py) · [示例](autoscout24-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 2/2](docs/live-verification/latest.md#autoscout24-scraper) | [2026-12-27](docs/live-verification/latest.md#autoscout24-scraper) |
| [Best Buy](bestbuy-scraper/) | [商品与评论](bestbuy-scraper/results/) | [源码](bestbuy-scraper/bestbuy.py) · [示例](bestbuy-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 4/4](docs/live-verification/latest.md#bestbuy-scraper) | [2026-12-27](docs/live-verification/latest.md#bestbuy-scraper) |
| [ChatGPT](chatgpt-scraper/) | [对话内容](chatgpt-scraper/results/) | [源码](chatgpt-scraper/chatgpt.py) · [示例](chatgpt-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 1/1](docs/live-verification/latest.md#chatgpt-scraper) | [2026-12-27](docs/live-verification/latest.md#chatgpt-scraper) |
| [Emirates](emirates-scraper/) | [航班](emirates-scraper/results/) | [源码](emirates-scraper/emirates.py) · [示例](emirates-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 1/1](docs/live-verification/latest.md#emirates-scraper) | [2026-12-27](docs/live-verification/latest.md#emirates-scraper) |
| [Facebook](facebook-scraper/) | [活动与公开帖子](facebook-scraper/results/) | [源码](facebook-scraper/facebook.py) · [示例](facebook-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 4/4](docs/live-verification/latest.md#facebook-scraper) | [2026-12-27](docs/live-verification/latest.md#facebook-scraper) |
| [FASHIONPHILE](fashionphile-scraper/) | [商品](fashionphile-scraper/results/) | [源码](fashionphile-scraper/fashionphile.py) · [示例](fashionphile-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 2/2](docs/live-verification/latest.md#fashionphile-scraper) | [2026-12-27](docs/live-verification/latest.md#fashionphile-scraper) |
| [GOAT](goat-scraper/) | [商品](goat-scraper/results/) | [源码](goat-scraper/goat.py) · [示例](goat-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 2/2](docs/live-verification/latest.md#goat-scraper) | [2026-12-27](docs/live-verification/latest.md#goat-scraper) |
| [Goibibo](goibibo-scraper/) | [酒店与航班](goibibo-scraper/results/) | [源码](goibibo-scraper/goibibo.py) · [示例](goibibo-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 2/2](docs/live-verification/latest.md#goibibo-scraper) | [2026-12-27](docs/live-verification/latest.md#goibibo-scraper) |
| [Goodreads](goodreads-scraper/) | [图书与评论](goodreads-scraper/results/) | [源码](goodreads-scraper/goodreads.py) · [示例](goodreads-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 4/4](docs/live-verification/latest.md#goodreads-scraper) | [2026-12-27](docs/live-verification/latest.md#goodreads-scraper) |
| [Google Play](google-play-scraper/) | [应用与评论](google-play-scraper/results/) | [源码](google-play-scraper/google_play.py) · [示例](google-play-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 3/3](docs/live-verification/latest.md#google-play-scraper) | [2026-12-27](docs/live-verification/latest.md#google-play-scraper) |
| [IMDb](imdb-scraper/) | [影视、人物与评论](imdb-scraper/results/) | [源码](imdb-scraper/imdb.py) · [示例](imdb-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 5/5](docs/live-verification/latest.md#imdb-scraper) | [2026-12-27](docs/live-verification/latest.md#imdb-scraper) |
| [Imovelweb](imovelweb-scraper/) | [房源](imovelweb-scraper/results/) | [源码](imovelweb-scraper/imovelweb.py) · [示例](imovelweb-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 2/2](docs/live-verification/latest.md#imovelweb-scraper) | [2026-12-27](docs/live-verification/latest.md#imovelweb-scraper) |
| [KAYAK](kayak-scraper/) | [航班](kayak-scraper/results/) | [源码](kayak-scraper/kayak.py) · [示例](kayak-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 1/1](docs/live-verification/latest.md#kayak-scraper) | [2026-12-27](docs/live-verification/latest.md#kayak-scraper) |
| [NAVER](naver-scraper/) | [搜索、博客与新闻](naver-scraper/results/) | [源码](naver-scraper/naver.py) · [示例](naver-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 4/4](docs/live-verification/latest.md#naver-scraper) | [2026-12-27](docs/live-verification/latest.md#naver-scraper) |
| [Rightmove](rightmove-scraper/) | [房源与位置](rightmove-scraper/results/) | [源码](rightmove-scraper/rightmove.py) · [示例](rightmove-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 2/2](docs/live-verification/latest.md#rightmove-scraper) | [2026-12-27](docs/live-verification/latest.md#rightmove-scraper) |
| [Similarweb](similarweb-scraper/) | [网站指标与趋势](similarweb-scraper/results/) | [源码](similarweb-scraper/similarweb.py) · [示例](similarweb-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 4/4](docs/live-verification/latest.md#similarweb-scraper) | [2026-12-27](docs/live-verification/latest.md#similarweb-scraper) |
| [Threads](threads-scraper/) | [帖子与账号](threads-scraper/results/) | [源码](threads-scraper/threads.py) · [示例](threads-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 2/2](docs/live-verification/latest.md#threads-scraper) | [2026-12-27](docs/live-verification/latest.md#threads-scraper) |
| [Ticketmaster](ticketmaster-scraper/) | [艺人与演出](ticketmaster-scraper/results/) | [源码](ticketmaster-scraper/ticketmaster.py) · [示例](ticketmaster-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 2/2](docs/live-verification/latest.md#ticketmaster-scraper) | [2026-12-27](docs/live-verification/latest.md#ticketmaster-scraper) |
| [Wellfound](wellfound-scraper/) | [公司](wellfound-scraper/results/) | [源码](wellfound-scraper/wellfound.py) · [示例](wellfound-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 2/2](docs/live-verification/latest.md#wellfound-scraper) | [2026-12-27](docs/live-verification/latest.md#wellfound-scraper) |
| [Zillow](zillow-scraper/) | [房源](zillow-scraper/results/) | [源码](zillow-scraper/zillow.py) · [示例](zillow-scraper/run.py) | [![通过](docs/assets/passed-zh.svg) 2/2](docs/live-verification/latest.md#zillow-scraper) | [2026-12-27](docs/live-verification/latest.md#zillow-scraper) |
| [Airbnb](airbnb-scraper/) | [民宿与房源详情](airbnb-scraper/results/) | [源码](airbnb-scraper/airbnb.py) · [示例](airbnb-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/2](docs/live-verification/latest.md#airbnb-scraper) | [2026-12-27](docs/live-verification/latest.md#airbnb-scraper) |
| [AliExpress](aliexpress-scraper/) | [商品与评论](aliexpress-scraper/results/) | [源码](aliexpress-scraper/aliexpress.py) · [示例](aliexpress-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 2/4](docs/live-verification/latest.md#aliexpress-scraper) | [2026-12-27](docs/live-verification/latest.md#aliexpress-scraper) |
| [Amazon](amazon-scraper/) | [商品与评论](amazon-scraper/results/) | [源码](amazon-scraper/amazon.py) · [示例](amazon-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/3](docs/live-verification/latest.md#amazon-scraper) | [2026-12-27](docs/live-verification/latest.md#amazon-scraper) |
| [Bing](bing-scraper/) | [搜索结果与关键词](bing-scraper/results/) | [源码](bing-scraper/bing.py) · [示例](bing-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/2](docs/live-verification/latest.md#bing-scraper) | [2026-12-27](docs/live-verification/latest.md#bing-scraper) |
| [Capterra](capterra-scraper/) | [软件分类与评论](capterra-scraper/results/) | [源码](capterra-scraper/capterra.py) · [示例](capterra-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/2](docs/live-verification/latest.md#capterra-scraper) | [2026-12-27](docs/live-verification/latest.md#capterra-scraper) |
| [eBay](ebay-scraper/) | [商品与规格](ebay-scraper/results/) | [源码](ebay-scraper/ebay.py) · [示例](ebay-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 2/3](docs/live-verification/latest.md#ebay-scraper) | [2026-12-27](docs/live-verification/latest.md#ebay-scraper) |
| [Expedia](expedia-scraper/) | [酒店与航班](expedia-scraper/results/) | [源码](expedia-scraper/expedia.py) · [示例](expedia-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/2](docs/live-verification/latest.md#expedia-scraper) | [2026-12-27](docs/live-verification/latest.md#expedia-scraper) |
| [G2](g2-scraper/) | [软件与评论](g2-scraper/results/) | [源码](g2-scraper/g2.py) · [示例](g2-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/3](docs/live-verification/latest.md#g2-scraper) | [2026-12-27](docs/live-verification/latest.md#g2-scraper) |
| [Glassdoor](glassdoor-scraper/) | [职位、薪资与评论](glassdoor-scraper/results/) | [源码](glassdoor-scraper/glassdoor.py) · [示例](glassdoor-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 2/4](docs/live-verification/latest.md#glassdoor-scraper) | [2026-12-27](docs/live-verification/latest.md#glassdoor-scraper) |
| [Google](google-scraper/) | [搜索、地图与 AI 模式](google-scraper/results/) | [源码](google-scraper/google.py) · [示例](google-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/5](docs/live-verification/latest.md#google-scraper) | [2026-12-27](docs/live-verification/latest.md#google-scraper) |
| [Google Flights](google-flights-scraper/) | [航班与票价趋势](google-flights-scraper/results/) | [源码](google-flights-scraper/google_flights.py) · [示例](google-flights-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/2](docs/live-verification/latest.md#google-flights-scraper) | [2026-12-27](docs/live-verification/latest.md#google-flights-scraper) |
| [idealista](idealista-scraper/) | [房源](idealista-scraper/results/) | [源码](idealista-scraper/idealista.py) · [示例](idealista-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 2/3](docs/live-verification/latest.md#idealista-scraper) | [2026-12-27](docs/live-verification/latest.md#idealista-scraper) |
| [idealo](idealo-scraper/) | [商品与价格历史](idealo-scraper/results/) | [源码](idealo-scraper/idealo.py) · [示例](idealo-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 2/4](docs/live-verification/latest.md#idealo-scraper) | [2026-12-27](docs/live-verification/latest.md#idealo-scraper) |
| [Immowelt](immowelt-scraper/) | [房源](immowelt-scraper/results/) | [源码](immowelt-scraper/immowelt.py) · [示例](immowelt-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/2](docs/live-verification/latest.md#immowelt-scraper) | [2026-12-27](docs/live-verification/latest.md#immowelt-scraper) |
| [Instagram](instagram-scraper/) | [账号、帖子与评论](instagram-scraper/results/) | [源码](instagram-scraper/instagram.py) · [示例](instagram-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 3/4](docs/live-verification/latest.md#instagram-scraper) | [2026-12-27](docs/live-verification/latest.md#instagram-scraper) |
| [leboncoin](leboncoin-scraper/) | [分类广告](leboncoin-scraper/results/) | [源码](leboncoin-scraper/leboncoin.py) · [示例](leboncoin-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/2](docs/live-verification/latest.md#leboncoin-scraper) | [2026-12-27](docs/live-verification/latest.md#leboncoin-scraper) |
| [LinkedIn](linkedin-scraper/) | [公司、职位与文章](linkedin-scraper/results/) | [源码](linkedin-scraper/linkedin.py) · [示例](linkedin-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 3/5](docs/live-verification/latest.md#linkedin-scraper) | [2026-12-27](docs/live-verification/latest.md#linkedin-scraper) |
| [Maersk](maersk-scraper/) | [船期与物流轨迹](maersk-scraper/results/) | [源码](maersk-scraper/maersk.py) · [示例](maersk-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/2](docs/live-verification/latest.md#maersk-scraper) | [2026-12-27](docs/live-verification/latest.md#maersk-scraper) |
| [Pinterest](pinterest-scraper/) | [图钉、画板与账号](pinterest-scraper/results/) | [源码](pinterest-scraper/pinterest.py) · [示例](pinterest-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 4/5](docs/live-verification/latest.md#pinterest-scraper) | [2026-12-27](docs/live-verification/latest.md#pinterest-scraper) |
| [Realtor.com](realtorcom-scraper/) | [房源](realtorcom-scraper/results/) | [源码](realtorcom-scraper/realtorcom.py) · [示例](realtorcom-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/3](docs/live-verification/latest.md#realtorcom-scraper) | [2026-12-27](docs/live-verification/latest.md#realtorcom-scraper) |
| [Redfin](redfin-scraper/) | [买卖与出租房源](redfin-scraper/results/) | [源码](redfin-scraper/redfin.py) · [示例](redfin-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 2/3](docs/live-verification/latest.md#redfin-scraper) | [2026-12-27](docs/live-verification/latest.md#redfin-scraper) |
| [Shopify](shopify-scraper/) | [商品与系列](shopify-scraper/results/) | [源码](shopify-scraper/shopify.py) · [示例](shopify-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 4/5](docs/live-verification/latest.md#shopify-scraper) | [2026-12-27](docs/live-verification/latest.md#shopify-scraper) |
| [StockX](stockx-scraper/) | [商品](stockx-scraper/results/) | [源码](stockx-scraper/stockx.py) · [示例](stockx-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/2](docs/live-verification/latest.md#stockx-scraper) | [2026-12-27](docs/live-verification/latest.md#stockx-scraper) |
| [Target](target-scraper/) | [商品、库存与门店](target-scraper/results/) | [源码](target-scraper/target.py) · [示例](target-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 2/5](docs/live-verification/latest.md#target-scraper) | [2026-12-27](docs/live-verification/latest.md#target-scraper) |
| [TikTok](tiktok-scraper/) | [视频、账号与评论](tiktok-scraper/results/) | [源码](tiktok-scraper/tiktok.py) · [示例](tiktok-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 4/5](docs/live-verification/latest.md#tiktok-scraper) | [2026-12-27](docs/live-verification/latest.md#tiktok-scraper) |
| [Vestiaire Collective](vestiairecollective-scraper/) | [商品](vestiairecollective-scraper/results/) | [源码](vestiairecollective-scraper/vestiairecollective.py) · [示例](vestiairecollective-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/2](docs/live-verification/latest.md#vestiairecollective-scraper) | [2026-12-27](docs/live-verification/latest.md#vestiairecollective-scraper) |
| [Walmart](walmart-scraper/) | [商品](walmart-scraper/results/) | [源码](walmart-scraper/walmart.py) · [示例](walmart-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/2](docs/live-verification/latest.md#walmart-scraper) | [2026-12-27](docs/live-verification/latest.md#walmart-scraper) |
| [Yellow Pages](yellowpages-scraper/) | [商家信息](yellowpages-scraper/results/) | [源码](yellowpages-scraper/yellowpages.py) · [示例](yellowpages-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 1/2](docs/live-verification/latest.md#yellowpages-scraper) | [2026-12-27](docs/live-verification/latest.md#yellowpages-scraper) |
| [YouTube](youtube-scraper/) | [视频、频道与字幕](youtube-scraper/results/) | [源码](youtube-scraper/youtube.py) · [示例](youtube-scraper/run.py) | [![部分通过](docs/assets/partial-zh.svg) 2/7](docs/live-verification/latest.md#youtube-scraper) | [2026-12-27](docs/live-verification/latest.md#youtube-scraper) |
| [DHL](dhl-scraper/) | [物流轨迹](dhl-scraper/results/) | [源码](dhl-scraper/dhl.py) · [示例](dhl-scraper/run.py) | ![跳过](docs/assets/skipped_by_user-zh.svg) | [2026-11-11](docs/live-verification/2026-11-11.md) |
| [Air France](airfrance-scraper/) | [航班](airfrance-scraper/results/) | [源码](airfrance-scraper/airfrance.py) · [示例](airfrance-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/1](docs/live-verification/latest.md#airfrance-scraper) | [2026-12-27](docs/live-verification/latest.md#airfrance-scraper) |
| [Allegro](allegro-scraper/) | [商品](allegro-scraper/results/) | [源码](allegro-scraper/allegro.py) · [示例](allegro-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#allegro-scraper) | [2026-12-27](docs/live-verification/latest.md#allegro-scraper) |
| [Booking.com](bookingcom-scraper/) | [酒店与评论](bookingcom-scraper/results/) | [源码](bookingcom-scraper/bookingcom.py) · [示例](bookingcom-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/3](docs/live-verification/latest.md#bookingcom-scraper) | [2026-12-27](docs/live-verification/latest.md#bookingcom-scraper) |
| [Crunchbase](crunchbase-scraper/) | [公司与人物](crunchbase-scraper/results/) | [源码](crunchbase-scraper/crunchbase.py) · [示例](crunchbase-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#crunchbase-scraper) | [2026-12-27](docs/live-verification/latest.md#crunchbase-scraper) |
| [DigiKey](digikey-scraper/) | [元器件与分类](digikey-scraper/results/) | [源码](digikey-scraper/digikey.py) · [示例](digikey-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/3](docs/live-verification/latest.md#digikey-scraper) | [2026-12-27](docs/live-verification/latest.md#digikey-scraper) |
| [Domain.com.au](domaincom-scraper/) | [房源](domaincom-scraper/results/) | [源码](domaincom-scraper/domaincom.py) · [示例](domaincom-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#domaincom-scraper) | [2026-12-27](docs/live-verification/latest.md#domaincom-scraper) |
| [Etsy](etsy-scraper/) | [商品与店铺](etsy-scraper/results/) | [源码](etsy-scraper/etsy.py) · [示例](etsy-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/3](docs/live-verification/latest.md#etsy-scraper) | [2026-12-27](docs/live-verification/latest.md#etsy-scraper) |
| [Google Jobs](google-jobs-scraper/) | [职位](google-jobs-scraper/results/) | [源码](google-jobs-scraper/google_jobs.py) · [示例](google-jobs-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/1](docs/live-verification/latest.md#google-jobs-scraper) | [2026-12-27](docs/live-verification/latest.md#google-jobs-scraper) |
| [Homegate](homegate-scraper/) | [房源](homegate-scraper/results/) | [源码](homegate-scraper/homegate.py) · [示例](homegate-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#homegate-scraper) | [2026-12-27](docs/live-verification/latest.md#homegate-scraper) |
| [ImmobilienScout24](immobilienscout24-scraper/) | [德国房源](immobilienscout24-scraper/results/) | [源码](immobilienscout24-scraper/immobilienscout24.py) · [示例](immobilienscout24-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#immobilienscout24-scraper) | [2026-12-27](docs/live-verification/latest.md#immobilienscout24-scraper) |
| [ImmoScout24](immoscout24-scraper/) | [瑞士房源](immoscout24-scraper/results/) | [源码](immoscout24-scraper/immoscout24.py) · [示例](immoscout24-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#immoscout24-scraper) | [2026-12-27](docs/live-verification/latest.md#immoscout24-scraper) |
| [Indeed](indeed-scraper/) | [职位](indeed-scraper/results/) | [源码](indeed-scraper/indeed.py) · [示例](indeed-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#indeed-scraper) | [2026-12-27](docs/live-verification/latest.md#indeed-scraper) |
| [LoopNet](loopnet-scraper/) | [商业地产](loopnet-scraper/results/) | [源码](loopnet-scraper/loopnet.py) · [示例](loopnet-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#loopnet-scraper) | [2026-12-27](docs/live-verification/latest.md#loopnet-scraper) |
| [Lowe’s](lowes-scraper/) | [商品与门店](lowes-scraper/results/) | [源码](lowes-scraper/lowes.py) · [示例](lowes-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/3](docs/live-verification/latest.md#lowes-scraper) | [2026-12-27](docs/live-verification/latest.md#lowes-scraper) |
| [Marriott](marriott-scraper/) | [酒店](marriott-scraper/results/) | [源码](marriott-scraper/marriott.py) · [示例](marriott-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#marriott-scraper) | [2026-12-27](docs/live-verification/latest.md#marriott-scraper) |
| [Mouser](mouser-scraper/) | [电子元器件](mouser-scraper/results/) | [源码](mouser-scraper/mouser.py) · [示例](mouser-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#mouser-scraper) | [2026-12-27](docs/live-verification/latest.md#mouser-scraper) |
| [Nordstrom](nordstorm-scraper/) | [商品](nordstorm-scraper/results/) | [源码](nordstorm-scraper/nordstorm.py) · [示例](nordstorm-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#nordstorm-scraper) | [2026-12-27](docs/live-verification/latest.md#nordstorm-scraper) |
| [Perplexity](perplexity-scraper/) | [问答](perplexity-scraper/results/) | [源码](perplexity-scraper/perplexity.py) · [示例](perplexity-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/1](docs/live-verification/latest.md#perplexity-scraper) | [2026-12-27](docs/live-verification/latest.md#perplexity-scraper) |
| [realestate.com.au](realestatecom-scraper/) | [房源](realestatecom-scraper/results/) | [源码](realestatecom-scraper/realestate.py) · [示例](realestatecom-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#realestatecom-scraper) | [2026-12-27](docs/live-verification/latest.md#realestatecom-scraper) |
| [Reddit](reddit-scraper/) | [帖子与评论](reddit-scraper/results/) | [源码](reddit-scraper/reddit.py) · [示例](reddit-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/4](docs/live-verification/latest.md#reddit-scraper) | [2026-12-27](docs/live-verification/latest.md#reddit-scraper) |
| [RS Online](rs-online-scraper/) | [零件与分类](rs-online-scraper/results/) | [源码](rs-online-scraper/rs_online.py) · [示例](rs-online-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/3](docs/live-verification/latest.md#rs-online-scraper) | [2026-12-27](docs/live-verification/latest.md#rs-online-scraper) |
| [SeLoger](seloger-scraper/) | [房源](seloger-scraper/results/) | [源码](seloger-scraper/seloger.py) · [示例](seloger-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#seloger-scraper) | [2026-12-27](docs/live-verification/latest.md#seloger-scraper) |
| [Skyscanner](skyscanner-scraper/) | [航班](skyscanner-scraper/results/) | [源码](skyscanner-scraper/skyscanner.py) · [示例](skyscanner-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/1](docs/live-verification/latest.md#skyscanner-scraper) | [2026-12-27](docs/live-verification/latest.md#skyscanner-scraper) |
| [Tripadvisor](tripadvisor-scraper/) | [酒店与目的地](tripadvisor-scraper/results/) | [源码](tripadvisor-scraper/tripadvisor.py) · [示例](tripadvisor-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/3](docs/live-verification/latest.md#tripadvisor-scraper) | [2026-12-27](docs/live-verification/latest.md#tripadvisor-scraper) |
| [Trustpilot](trustpilot-scraper/) | [公司与评论](trustpilot-scraper/results/) | [源码](trustpilot-scraper/trustpilot.py) · [示例](trustpilot-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/3](docs/live-verification/latest.md#trustpilot-scraper) | [2026-12-27](docs/live-verification/latest.md#trustpilot-scraper) |
| [X (Twitter)](twitter-scraper/) | [帖子与账号](twitter-scraper/results/) | [源码](twitter-scraper/twitter.py) · [示例](twitter-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#twitter-scraper) | [2026-12-27](docs/live-verification/latest.md#twitter-scraper) |
| [Yelp](yelp-scraper/) | [商家与评论](yelp-scraper/results/) | [源码](yelp-scraper/yelp.py) · [示例](yelp-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/3](docs/live-verification/latest.md#yelp-scraper) | [2026-12-27](docs/live-verification/latest.md#yelp-scraper) |
| [ZoomInfo](zoominfo-scraper/) | [公司与常见问题](zoominfo-scraper/results/) | [源码](zoominfo-scraper/zoominfo.py) · [示例](zoominfo-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/3](docs/live-verification/latest.md#zoominfo-scraper) | [2026-12-27](docs/live-verification/latest.md#zoominfo-scraper) |
| [Zoopla](zoopla-scraper/) | [房源](zoopla-scraper/results/) | [源码](zoopla-scraper/zoopla.py) · [示例](zoopla-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#zoopla-scraper) | [2026-12-27](docs/live-verification/latest.md#zoopla-scraper) |
| [Zoro](zoro-scraper/) | [商品](zoro-scraper/results/) | [源码](zoro-scraper/zoro.py) · [示例](zoro-scraper/run.py) | [![未通过](docs/assets/failed-zh.svg) 0/2](docs/live-verification/latest.md#zoro-scraper) | [2026-12-27](docs/live-verification/latest.md#zoro-scraper) |

<!-- CATALOG:END -->

添加站点时，请提供解析模块、`run.py`、测试和 `results/`，在 [catalog.json](docs/catalog.json) 登记函数与中英文说明，再运行 `python scripts/update_catalog.py` 同步两版 README 和 `llms.txt`。
