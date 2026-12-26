# pandaData 接口清单（260 个目录条目 / 246 个独立接口，含返回字段）

> **学习交流**：本清单用于学习与研究，记录每个数据项的含义与返回字段。
> 在线测试：从文档站对应页面点「测试」，可查看示例参数与实际返回的数据截面；结果可能只含部分记录或时间范围，不代表全量数据。

> 接口定义来源 `apis.json`（schema `pandastock.api.v3`，`generated_at=2026-11-30`，目录条目 260 个）。
> 14 个 Level2 订阅/按代码订阅接口同时挂载在「Level2数据」与「可转债」两个分类下（同一 function、同一 topic），**独立接口数为 246 个**。
> `get_ch_stock_ddx_data()` 由 SDK 实现，不在站点目录中。

> 未列出在线测试入口的接口，仅表示文档站未提供测试按钮，不代表其他含义。

## 接口总览（260 个目录条目）

| 分类 | 接口名称 | 方法(function) | 在线测试 |
|---|---|---|---|
| 个股数据 | 获取股票列表 | `get_ch_stock` | [在线测试](http://120.26.45.202/#/api/get_ch_stock) |
| 个股数据 | 每日ST股信息 | `get_ch_stock_st_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_st_history) |
| 个股数据 | 订阅实时行情通道 | `subscribe_ch_stock_real` | — |
| 个股数据 | 订阅北证个股实时行情 | `subscribe_ch_bj_stock_real` | — |
| 个股数据 | 获取所有个股实时行情 | `get_ch_stock_real` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_real) |
| 个股数据 | 获取单只个股实时行情 | `get_ch_one_stock_real` | [在线测试](http://120.26.45.202/#/api/get_ch_one_stock_real) |
| 个股数据 | 个股实时分钟K线 | `get_ch_stock_minute_real` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_minute_real) |
| 个股数据 | 个股1分钟数据 | `get_ch_stock_minute_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_minute_history) |
| 个股数据 | 个股分时图 | `get_ch_stock_time_line` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_time_line) |
| 个股数据 | 个股昨日分时图 | `get_ch_stock_time_line_yes` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_time_line_yes) |
| 个股数据 | 个股五日分时 | `get_ch_stock_five_days_time_line` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_five_days_time_line) |
| 个股数据 | 个股竞价分时数据 | `get_ch_stock_auction_time_line` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_auction_time_line) |
| 个股数据 | 前复权日线 | `get_ch_stock_front_day_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_front_day_history) |
| 个股数据 | 前复权周线 | `get_ch_stock_front_week_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_front_week_history) |
| 个股数据 | 前复权月线 | `get_ch_stock_front_month_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_front_month_history) |
| 个股数据 | 后复权日线 | `get_ch_stock_back_day_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_back_day_history) |
| 个股数据 | 后复权周线 | `get_ch_stock_back_week_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_back_week_history) |
| 个股数据 | 后复权月线 | `get_ch_stock_back_month_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_back_month_history) |
| 个股数据 | 个股实时逐笔成交 | `get_ch_stock_transaction_real` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_transaction_real) |
| 个股数据 | 历史分笔 | `get_ch_stock_transaction_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_transaction_history) |
| 个股数据 | 十大股东 | `get_ch_stock_ten_holders` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_ten_holders) |
| 个股数据 | 十大流通股东 | `get_ch_stock_ten_circulating_holders` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_ten_circulating_holders) |
| 个股数据 | 股东人数历史 | `get_ch_stock_share_holder` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_share_holder) |
| 个股数据 | 个股除权除息历史 | `get_ch_stock_dividend_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_dividend_history) |
| 个股数据 | 年度高送转/分红 | `get_ch_year_high_stock_dividend` | [在线测试](http://120.26.45.202/#/api/get_ch_year_high_stock_dividend) |
| 个股数据 | 年度解禁数据 | `get_ch_year_stock_lock_up` | [在线测试](http://120.26.45.202/#/api/get_ch_year_stock_lock_up) |
| 个股数据 | 大宗交易历史 | `get_ch_stock_block_trading` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_block_trading) |
| 个股数据 | 增减持历史 | `get_ch_stock_inc_or_dec` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_inc_or_dec) |
| 个股数据 | 个股股本变化历史 | `get_ch_stock_share_capital` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_share_capital) |
| 个股数据 | 个股一致行动人信息 | `get_ch_stock_pacs` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_pacs) |
| 个股数据 | 个股公告 | `get_ch_stock_announce` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_announce) |
| 个股数据 | 个股研报 | `get_ch_stock_research_report` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_research_report) |
| 个股数据 | 历史暗盘资金 | `get_ch_stock_dark_rank_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_dark_rank_history) |
| 个股数据 | 个股资金流明细历史 | `get_ch_stock_fund_flow_detail_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_fund_flow_detail_history) |
| 个股数据 | 1日融资买入排行 | `get_ch_rz_buy_1_day` | [在线测试](http://120.26.45.202/#/api/get_ch_rz_buy_1_day) |
| 个股数据 | 5日融资买入排行 | `get_ch_rz_buy_5_day` | [在线测试](http://120.26.45.202/#/api/get_ch_rz_buy_5_day) |
| 个股数据 | 20日融资买入排行 | `get_ch_rz_buy_20_day` | [在线测试](http://120.26.45.202/#/api/get_ch_rz_buy_20_day) |
| 个股数据 | 获取个股实时筹码峰数据 | `get_ch_stock_chip_data` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_chip_data) |
| 个股数据 | 日内实时暗盘资金 | `get_ch_stock_dark_rank` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_dark_rank) |
| 个股数据 | 主力评分数据 | `get_ch_stock_primer_info` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_primer_info) |
| 个股数据 | 人气排名数据 | `get_ch_stock_attention_tank` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_attention_tank) |
| 个股数据 | 个股资金流 | `get_ch_stock_fund_flow` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_fund_flow) |
| 个股数据 | 不复权日线 | `get_ch_stock_none_day_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_none_day_history) |
| 个股数据 | 订阅单只个股实时行情 | `subscribe_ch_stock_real_single` | — |
| 个股数据 | 批量订阅个股实时行情 | `subscribe_ch_stock_real_batch` | — |
| 板块数据 | 获取概念板块列表 | `get_ch_concept` | [在线测试](http://120.26.45.202/#/api/get_ch_concept) |
| 板块数据 | 获取行业板块列表 | `get_ch_industry` | [在线测试](http://120.26.45.202/#/api/get_ch_industry) |
| 板块数据 | 订阅概念板块实时行情通道 | `subscribe_ch_concept_real` | — |
| 板块数据 | 获取概念板块实时行情 | `get_ch_concept_real` | [在线测试](http://120.26.45.202/#/api/get_ch_concept_real) |
| 板块数据 | 订阅行业板块实时行情通道 | `subscribe_ch_industry_real` | — |
| 板块数据 | 获取行业板块实时行情 | `get_ch_industry_real` | [在线测试](http://120.26.45.202/#/api/get_ch_industry_real) |
| 板块数据 | 概念板块日线 | `get_ch_concept_day_history` | [在线测试](http://120.26.45.202/#/api/get_ch_concept_day_history) |
| 板块数据 | 概念板块周线 | `get_ch_concept_week_history` | [在线测试](http://120.26.45.202/#/api/get_ch_concept_week_history) |
| 板块数据 | 概念板块月线 | `get_ch_concept_month_history` | [在线测试](http://120.26.45.202/#/api/get_ch_concept_month_history) |
| 板块数据 | 行业板块日线 | `get_ch_industry_day_history` | [在线测试](http://120.26.45.202/#/api/get_ch_industry_day_history) |
| 板块数据 | 行业板块周线 | `get_ch_industry_week_history` | [在线测试](http://120.26.45.202/#/api/get_ch_industry_week_history) |
| 板块数据 | 行业板块月线 | `get_ch_industry_month_history` | [在线测试](http://120.26.45.202/#/api/get_ch_industry_month_history) |
| 板块数据 | 获取A数据源概念板块列表 | `get_ch_sa_concept_list` | [在线测试](http://120.26.45.202/#/api/get_ch_sa_concept_list) |
| 板块数据 | 获取A数据源概念板块实时行情 | `get_ch_sa_concept_real` | [在线测试](http://120.26.45.202/#/api/get_ch_sa_concept_real) |
| 板块数据 | 获取A数据源概念板块日K线 | `get_ch_sa_concept_day_k` | [在线测试](http://120.26.45.202/#/api/get_ch_sa_concept_day_k) |
| 板块数据 | 订阅A概念板块实时行情 | `subscribe_ch_sa_concept_real` | — |
| 板块数据 | 获取A数据源行业板块列表 | `get_ch_sa_industry_list` | [在线测试](http://120.26.45.202/#/api/get_ch_sa_industry_list) |
| 板块数据 | 获取A数据源行业板块实时行情 | `get_ch_sa_industry_real` | [在线测试](http://120.26.45.202/#/api/get_ch_sa_industry_real) |
| 板块数据 | 获取A数据源行业板块日K线 | `get_ch_sa_industry_day_k` | [在线测试](http://120.26.45.202/#/api/get_ch_sa_industry_day_k) |
| 板块数据 | 订阅A行业板块实时行情 | `subscribe_ch_sa_industry_real` | — |
| 板块数据 | 订阅A概念板块实时资金流 | `subscribe_ch_sa_concept_money_flow` | — |
| 板块数据 | 订阅A行业板块实时资金流 | `subscribe_ch_sa_industry_money_flow` | — |
| 指数数据 | 指数日线 | `get_ch_market_day_history` | [在线测试](http://120.26.45.202/#/api/get_ch_market_day_history) |
| 指数数据 | 指数周线 | `get_ch_market_week_history` | [在线测试](http://120.26.45.202/#/api/get_ch_market_week_history) |
| 指数数据 | 指数月线 | `get_ch_market_month_history` | [在线测试](http://120.26.45.202/#/api/get_ch_market_month_history) |
| 指数数据 | 沪深300成分股权重 | `get_ch_hs300_constituent_weight_history` | [在线测试](http://120.26.45.202/#/api/get_ch_hs300_constituent_weight_history) |
| 指数数据 | 上证50成分股权重 | `get_ch_sz50_constituent_weight_history` | [在线测试](http://120.26.45.202/#/api/get_ch_sz50_constituent_weight_history) |
| 指数数据 | 中证500成分股权重 | `get_ch_zz500_constituent_weight_history` | [在线测试](http://120.26.45.202/#/api/get_ch_zz500_constituent_weight_history) |
| 指数数据 | 中证1000成分股权重 | `get_ch_zz1000_constituent_weight_history` | [在线测试](http://120.26.45.202/#/api/get_ch_zz1000_constituent_weight_history) |
| 指数数据 | 涨跌停数量历史 | `get_ch_limit_up_down` | [在线测试](http://120.26.45.202/#/api/get_ch_limit_up_down) |
| 指数数据 | 交易日涨跌分布时序数据 | `get_ch_zd_map_history` | [在线测试](http://120.26.45.202/#/api/get_ch_zd_map_history) |
| 指数数据 | 涨停股历史数据 | `get_ch_zt_stock_history` | [在线测试](http://120.26.45.202/#/api/get_ch_zt_stock_history) |
| 指数数据 | 交易日涨停股信息 | `get_ch_lb_stock_history` | [在线测试](http://120.26.45.202/#/api/get_ch_lb_stock_history) |
| 指数数据 | 龙虎榜数据 | `get_lhb_data` | [在线测试](http://120.26.45.202/#/api/get_lhb_data) |
| 指数数据 | 交易日涨跌停时序数据 | `get_ch_limit_up_down_history` | [在线测试](http://120.26.45.202/#/api/get_ch_limit_up_down_history) |
| 指数数据 | 上交所每日统计信息 | `get_sh_market_daily_info` | [在线测试](http://120.26.45.202/#/api/get_sh_market_daily_info) |
| 指数数据 | 上交所每周统计信息 | `get_sh_market_week_info` | [在线测试](http://120.26.45.202/#/api/get_sh_market_week_info) |
| 指数数据 | 上交所每月统计信息 | `get_sh_market_month_info` | [在线测试](http://120.26.45.202/#/api/get_sh_market_month_info) |
| 指数数据 | 交易日全天成交额数据 | `get_ch_market_amount_curve_history` | [在线测试](http://120.26.45.202/#/api/get_ch_market_amount_curve_history) |
| 指数数据 | 全市场PE/PB 日数据历史 | `get_ch_market_pe_pb_day_history` | [在线测试](http://120.26.45.202/#/api/get_ch_market_pe_pb_day_history) |
| 指数数据 | 全市场PE/PB 月数据历史 | `get_ch_market_pe_pb_month_history` | [在线测试](http://120.26.45.202/#/api/get_ch_market_pe_pb_month_history) |
| 指数数据 | 市场每个交易日涨跌平数量 | `get_ch_day_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_day_zd_count_history) |
| 指数数据 | 上证A股每个交易日涨跌平数量 | `get_ch_sh_day_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_sh_day_zd_count_history) |
| 指数数据 | 深圳A股每个交易日涨跌平数量 | `get_ch_sz_day_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_sz_day_zd_count_history) |
| 指数数据 | 创业板每个交易日涨跌平数量 | `get_ch_cyb_day_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_cyb_day_zd_count_history) |
| 指数数据 | 科创板每个交易日涨跌平数量 | `get_ch_kcb_day_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_kcb_day_zd_count_history) |
| 指数数据 | 北证每个交易日涨跌平数量 | `get_ch_bj_day_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_bj_day_zd_count_history) |
| 指数数据 | 市场每个交易周涨跌平数量 | `get_ch_week_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_week_zd_count_history) |
| 指数数据 | 上证A股每个交易周涨跌平数量 | `get_ch_sh_week_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_sh_week_zd_count_history) |
| 指数数据 | 深圳A股每个交易周涨跌平数量 | `get_ch_sz_week_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_sz_week_zd_count_history) |
| 指数数据 | 创业板每个交易周涨跌平数量 | `get_ch_cyb_week_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_cyb_week_zd_count_history) |
| 指数数据 | 科创板每个交易周涨跌平数量 | `get_ch_kcb_week_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_kcb_week_zd_count_history) |
| 指数数据 | 北证每个交易周涨跌平数量 | `get_ch_bj_week_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_bj_week_zd_count_history) |
| 指数数据 | 市场每个交易月涨跌平数量 | `get_ch_month_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_month_zd_count_history) |
| 指数数据 | 上证A股每个交易月涨跌平数量 | `get_ch_sh_month_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_sh_month_zd_count_history) |
| 指数数据 | 深圳A股每个交易月涨跌平数量 | `get_ch_sz_month_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_sz_month_zd_count_history) |
| 指数数据 | 创业板每个交易月涨跌平数量 | `get_ch_cyb_month_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_cyb_month_zd_count_history) |
| 指数数据 | 科创板每个交易月涨跌平数量 | `get_ch_kcb_month_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_kcb_month_zd_count_history) |
| 指数数据 | 北证每个交易月涨跌平数量 | `get_ch_bj_month_zd_count_history` | [在线测试](http://120.26.45.202/#/api/get_ch_bj_month_zd_count_history) |
| 指数数据 | 订阅指数实时行情通道 | `subscribe_ch_market_real` | — |
| 指数数据 | 获取指数实时行情 | `get_ch_market_real` | [在线测试](http://120.26.45.202/#/api/get_ch_market_real) |
| 指数数据 | 市场实时涨跌停数量 | `get_ch_today_limit_up_down` | [在线测试](http://120.26.45.202/#/api/get_ch_today_limit_up_down) |
| 指数数据 | 市场实时涨跌分布时序数据 | `get_ch_market_zd_map` | [在线测试](http://120.26.45.202/#/api/get_ch_market_zd_map) |
| 指数数据 | 涨停股实时信息 | `get_ch_today_zt_stock` | [在线测试](http://120.26.45.202/#/api/get_ch_today_zt_stock) |
| 指数数据 | 市场实时涨停股列表 | `get_ch_today_lb_stock` | [在线测试](http://120.26.45.202/#/api/get_ch_today_lb_stock) |
| 指数数据 | 市场全天实时成交额 | `get_ch_market_amount_curve` | [在线测试](http://120.26.45.202/#/api/get_ch_market_amount_curve) |
| 指数数据 | 获取融资融券余额 | `get_rzrq_balance` | [在线测试](http://120.26.45.202/#/api/get_rzrq_balance) |
| 指数数据 | 全市场买卖对比 | `get_ch_all_market_bear_compare` | [在线测试](http://120.26.45.202/#/api/get_ch_all_market_bear_compare) |
| 指数数据 | 上证买卖对比 | `get_ch_sh_market_bear_compare` | [在线测试](http://120.26.45.202/#/api/get_ch_sh_market_bear_compare) |
| 指数数据 | 深证买卖对比 | `get_ch_sz_market_bear_compare` | [在线测试](http://120.26.45.202/#/api/get_ch_sz_market_bear_compare) |
| 指数数据 | 创业板买卖对比 | `get_ch_cyb_market_bear_compare` | [在线测试](http://120.26.45.202/#/api/get_ch_cyb_market_bear_compare) |
| 指数数据 | 科创板买卖对比 | `get_ch_kcb_market_bear_compare` | [在线测试](http://120.26.45.202/#/api/get_ch_kcb_market_bear_compare) |
| 指数数据 | 北证买卖对比 | `get_ch_bj_market_bear_compare` | [在线测试](http://120.26.45.202/#/api/get_ch_bj_market_bear_compare) |
| 指数数据 | 市场资金流历史 | `get_ch_market_fund_flow` | [在线测试](http://120.26.45.202/#/api/get_ch_market_fund_flow) |
| 指数数据 | A股交易日历 | `get_ch_calendar` | [在线测试](http://120.26.45.202/#/api/get_ch_calendar) |
| 指数数据 | 南向资金（港股通） | `get_south_bound` | [在线测试](http://120.26.45.202/#/api/get_south_bound) |
| Level2数据 | 订阅Level2实时数据通道 | `subscribe_ch_l2_data_real` | — |
| Level2数据 | 获取Level2实时数据 | `get_ch_l2_data_cur_real` | [在线测试](http://120.26.45.202/#/api/get_ch_l2_data_cur_real) |
| Level2数据 | 订阅大单数据(DDE)通道 | `subscribe_ch_ddx_data_real` | — |
| Level2数据 | 获取大单数据(DDE) | `get_ch_ddx_data_cur_real` | [在线测试](http://120.26.45.202/#/api/get_ch_ddx_data_cur_real) |
| Level2数据 | 获取个股历史大单历史数据 | `get_ch_stock_ddx_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_ddx_history) |
| Level2数据 | 个股DDE实时数据 | `get_ch_stock_ea_dde` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_ea_dde) |
| Level2数据 | 全量逐笔成交明细 | `subscribe_ch_l2_transaction_all` | — |
| Level2数据 | 全量十档行情 | `subscribe_ch_l2_depth_all` | — |
| Level2数据 | 个股千档数据 | `get_ch_stock_thousand_level_order` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_thousand_level_order) |
| Level2数据 | 订阅个股千档行情 | `subscribe_ch_stock_thousand_level` | — |
| Level2数据 | 个股实时大单成交明细 | `get_ch_stock_big_order` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_big_order) |
| Level2数据 | 个股l2分价成交明细 | `get_ch_stock_price_summarize` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_price_summarize) |
| Level2数据 | 个股l2分价成交明细历史 | `get_ch_stock_price_summarize_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_price_summarize_history) |
| Level2数据 | 个股实时资金流数据 | `get_ch_stock_l2_fund_flow_sa` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_l2_fund_flow_sa) |
| Level2数据 | 个股实时资金流通道 | `subscribe_ch_l2_stock_money_flow_all` | — |
| Level2数据 | 获取所有个股实时资金流列表 | `get_ch_all_stock_fund_flow` | [在线测试](http://120.26.45.202/#/api/get_ch_all_stock_fund_flow) |
| Level2数据 | 市场实时资金流数据 | `get_ch_all_market_l2_fund_flow` | [在线测试](http://120.26.45.202/#/api/get_ch_all_market_l2_fund_flow) |
| Level2数据 | 上证指数实时资金流数据 | `get_ch_sh_market_l2_fund_flow` | [在线测试](http://120.26.45.202/#/api/get_ch_sh_market_l2_fund_flow) |
| Level2数据 | 深圳市场实时资金流数据 | `get_ch_sz_market_l2_fund_flow` | [在线测试](http://120.26.45.202/#/api/get_ch_sz_market_l2_fund_flow) |
| Level2数据 | 创业板实时资金流数据 | `get_ch_cyb_market_l2_fund_flow` | [在线测试](http://120.26.45.202/#/api/get_ch_cyb_market_l2_fund_flow) |
| Level2数据 | 科创板实时资金流数据 | `get_ch_kcb_market_l2_fund_flow` | [在线测试](http://120.26.45.202/#/api/get_ch_kcb_market_l2_fund_flow) |
| Level2数据 | 逐笔还原通道 | `subscribe_ch_stock_l2_trans` | — |
| Level2数据 | 逐笔还原回放通道 | `subscribe_ch_stock_l2_replay_trans` | — |
| Level2数据 | 逐笔委托通道 | `subscribe_ch_stock_l2_order_ex` | — |
| Level2数据 | 逐笔委托回放通道 | `subscribe_ch_stock_l2_replay_order` | — |
| Level2数据 | 竞价匹配通道 | `subscribe_ch_stock_l2_auction` | — |
| Level2数据 | 竞价匹配回放通道 | `subscribe_ch_stock_l2_replay_auction` | — |
| Level2数据 | 订阅个股逐笔还原（按代码） | `ch_sub_trans_ex` | — |
| Level2数据 | 订阅个股逐笔委托（按代码） | `ch_sub_order_ex` | — |
| Level2数据 | 订阅个股竞价匹配（按代码） | `ch_sub_auction_ex` | — |
| Level2数据 | 订阅个股千档（按代码） | `ch_stock_sub_thousand_level` | — |
| Level2数据 | 回放个股逐笔还原（按代码） | `replay_ch_stock_tran` | — |
| Level2数据 | 回放个股逐笔委托（按代码） | `replay_ch_stock_order` | — |
| Level2数据 | 回放个股竞价匹配（按代码） | `replay_ch_stock_auction` | — |
| Level2数据 | 个股资金流(数据源D) | `get_ch_stock_fund_flow_source_d` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_fund_flow_source_d) |
| Level2数据 | 个股DDE(数据源D) | `get_ch_stock_dde_source_d` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_dde_source_d) |
| Level2数据 | 订阅单只个股L2资金流 | `subscribe_ch_l2_stock_money_flow_single` | — |
| Level2数据 | 批量订阅个股L2资金流 | `subscribe_ch_l2_stock_money_flow_batch` | — |
| 财务数据 | 利润表 | `get_ch_stock_income_statement` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_income_statement) |
| 财务数据 | 现金流表 | `get_ch_stock_cash_flow_statement` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_cash_flow_statement) |
| 财务数据 | 财务主表 | `get_ch_stock_financial_indicators` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_financial_indicators) |
| 财务数据 | 资产负债表 | `get_ch_stock_balance_sheet` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_balance_sheet) |
| 财务数据 | 财务辅助表 | `get_ch_stock_auxiliary_data` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_auxiliary_data) |
| 财务数据 | 股东表 | `get_ch_stock_share_capital_and_shareholders` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_share_capital_and_shareholders) |
| 财务数据 | 业绩预告 | `get_ch_stock_net_profit` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_net_profit) |
| 财务数据 | 财务核心指标(数据源C) | `get_ch_si_stock_fin_key_indicators` | [在线测试](http://120.26.45.202/#/api/get_ch_si_stock_fin_key_indicators) |
| 财务数据 | 利润表(数据源C) | `get_ch_si_stock_fin_income_statements` | [在线测试](http://120.26.45.202/#/api/get_ch_si_stock_fin_income_statements) |
| 财务数据 | 资产负债表(数据源C) | `get_ch_si_stock_fin_balance_sheet` | [在线测试](http://120.26.45.202/#/api/get_ch_si_stock_fin_balance_sheet) |
| 财务数据 | 现金流表(数据源C) | `get_ch_si_stock_fin_cash_flow` | [在线测试](http://120.26.45.202/#/api/get_ch_si_stock_fin_cash_flow) |
| 财务数据 | 个股财务核心指标(数据源B) | `get_ch_ea_stock_fin_key_indicators` | [在线测试](http://120.26.45.202/#/api/get_ch_ea_stock_fin_key_indicators) |
| 财务数据 | 个股资产负债表(数据源B) | `get_ch_ea_stock_fin_balance_sheet` | [在线测试](http://120.26.45.202/#/api/get_ch_ea_stock_fin_balance_sheet) |
| 财务数据 | 个股利润表(数据源B) | `get_ch_ea_stock_fin_income_statements` | [在线测试](http://120.26.45.202/#/api/get_ch_ea_stock_fin_income_statements) |
| 财务数据 | 个股现金流量表(数据源B) | `get_ch_ea_stock_fin_cash_flow` | [在线测试](http://120.26.45.202/#/api/get_ch_ea_stock_fin_cash_flow) |
| 新闻资讯 | 重点资讯新闻 | `get_core_new` | [在线测试](http://120.26.45.202/#/api/get_core_new) |
| 新闻资讯 | 国内主要新闻 | `get_domestic_financial_news` | [在线测试](http://120.26.45.202/#/api/get_domestic_financial_news) |
| 新闻资讯 | 国际主要新闻 | `get_global_financial_news` | [在线测试](http://120.26.45.202/#/api/get_global_financial_news) |
| 新闻资讯 | 时评类新闻 | `get_options_news` | [在线测试](http://120.26.45.202/#/api/get_options_news) |
| 新闻资讯 | 个股新闻 | `get_ch_stock_month_news` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_month_news) |
| 新闻资讯 | 财经快讯(数据源sn) | `get_ch_sn_kx` | [在线测试](http://120.26.45.202/#/api/get_ch_sn_kx) |
| 新闻资讯 | 财经快讯(数据源A) | `get_ch_sa_kx` | [在线测试](http://120.26.45.202/#/api/get_ch_sa_kx) |
| 可转债 | 订阅可转债实时行情通道 | `subscribe_ch_kzz_real` | — |
| 可转债 | 获取可转债实时行情 | `get_ch_kzz_cur_real` | [在线测试](http://120.26.45.202/#/api/get_ch_kzz_cur_real) |
| 可转债 | 获取可转债列表 | `get_ch_kzz_stock` | [在线测试](http://120.26.45.202/#/api/get_ch_kzz_stock) |
| 可转债 | 逐笔还原通道 | `subscribe_ch_stock_l2_trans` | — |
| 可转债 | 逐笔委托通道 | `subscribe_ch_stock_l2_order_ex` | — |
| 可转债 | 竞价匹配通道 | `subscribe_ch_stock_l2_auction` | — |
| 可转债 | 逐笔还原回放通道 | `subscribe_ch_stock_l2_replay_trans` | — |
| 可转债 | 逐笔委托回放通道 | `subscribe_ch_stock_l2_replay_order` | — |
| 可转债 | 竞价匹配回放通道 | `subscribe_ch_stock_l2_replay_auction` | — |
| 可转债 | 订阅个股千档行情 | `subscribe_ch_stock_thousand_level` | — |
| 可转债 | 订阅个股逐笔还原（按代码） | `ch_sub_trans_ex` | — |
| 可转债 | 订阅个股逐笔委托（按代码） | `ch_sub_order_ex` | — |
| 可转债 | 订阅个股竞价匹配（按代码） | `ch_sub_auction_ex` | — |
| 可转债 | 订阅个股千档（按代码） | `ch_stock_sub_thousand_level` | — |
| 可转债 | 回放个股逐笔还原（按代码） | `replay_ch_stock_tran` | — |
| 可转债 | 回放个股逐笔委托（按代码） | `replay_ch_stock_order` | — |
| 可转债 | 回放个股竞价匹配（按代码） | `replay_ch_stock_auction` | — |
| 可转债 | 可转债日K | `get_ch_kzz_stock_day_k` | [在线测试](http://120.26.45.202/#/api/get_ch_kzz_stock_day_k) |
| 可转债 | 订阅单只可转债实时行情 | `subscribe_ch_kzz_real_single` | — |
| 可转债 | 批量订阅可转债实时行情 | `subscribe_ch_kzz_real_batch` | — |
| ETF | 获取ETF基金列表 | `get_ch_etf_stock_list` | [在线测试](http://120.26.45.202/#/api/get_ch_etf_stock_list) |
| ETF | 获取ETF实时行情 | `get_ch_etf_real` | [在线测试](http://120.26.45.202/#/api/get_ch_etf_real) |
| ETF | 获取ETF日K线 | `get_ch_etf_day_k` | [在线测试](http://120.26.45.202/#/api/get_ch_etf_day_k) |
| ETF | 订阅ETF实时行情 | `subscribe_ch_etf_real` | — |
| 宏观数据 | 中国年度GDP同比增长率 | `get_ch_gdp_yearly_growth` | [在线测试](http://120.26.45.202/#/api/get_ch_gdp_yearly_growth) |
| 宏观数据 | 中国季度GDP同比增长率 | `get_ch_gdp_quarter_rate` | [在线测试](http://120.26.45.202/#/api/get_ch_gdp_quarter_rate) |
| 宏观数据 | 中国季度GDP环比增长率 | `get_ch_gdp_qoq_rate` | [在线测试](http://120.26.45.202/#/api/get_ch_gdp_qoq_rate) |
| 宏观数据 | 中国GDP 季度数据 | `get_ch_gdp_quarter_value` | [在线测试](http://120.26.45.202/#/api/get_ch_gdp_quarter_value) |
| 宏观数据 | 中国GDP年度值 | `get_ch_gdp_year_value` | [在线测试](http://120.26.45.202/#/api/get_ch_gdp_year_value) |
| 宏观数据 | 汇丰制造业PMI终值  | `get_hsbc_pmi_final` | [在线测试](http://120.26.45.202/#/api/get_hsbc_pmi_final) |
| 宏观数据 | 汇丰制造业PMI初值 | `get_hsbc_pmi_preliminary` | [在线测试](http://120.26.45.202/#/api/get_hsbc_pmi_preliminary) |
| 宏观数据 | 中国全社会用电量同比 | `get_ch_electricity_use_history` | [在线测试](http://120.26.45.202/#/api/get_ch_electricity_use_history) |
| 特色数据 | A股个股1分钟历史数据 | `a_stock_minute1_history` | — |
| 特色数据 | 当天严重异动个股 | `get_ch_stock_swing_today` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_swing_today) |
| 特色数据 | 严重异动历史 | `get_ch_stock_swing_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_swing_history) |
| 特色数据 | 当天多次异动个股 | `get_ch_stock_multi_swing_today` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_multi_swing_today) |
| 特色数据 | 隔夜委托榜 | `get_ch_gywt_today` | [在线测试](http://120.26.45.202/#/api/get_ch_gywt_today) |
| 特色数据 | 隔夜委托历史 | `get_ch_gywt_history` | [在线测试](http://120.26.45.202/#/api/get_ch_gywt_history) |
| 特色数据 | 财经日历 | `get_ch_finance_calendar` | [在线测试](http://120.26.45.202/#/api/get_ch_finance_calendar) |
| 特色数据 | 个股两融数据 | `get_ch_stock_margin` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_margin) |
| 特色数据 | 上交所两融数据 | `get_ch_sse_market_margin` | [在线测试](http://120.26.45.202/#/api/get_ch_sse_market_margin) |
| 特色数据 | 深交所两融数据 | `get_ch_szse_market_margin` | [在线测试](http://120.26.45.202/#/api/get_ch_szse_market_margin) |
| 特色数据 | 个股主买净额(实时) | `get_ch_stock_force_net_real` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_force_net_real) |
| 特色数据 | 个股主买净额(历史) | `get_ch_stock_force_net_history` | [在线测试](http://120.26.45.202/#/api/get_ch_stock_force_net_history) |
| 港股行情 | 订阅港股实时行情通道 | `subscribe_hk_stock_real` | — |
| 港股行情 | 获取港股实时行情 | `get_hk_stock_real` | [在线测试](http://120.26.45.202/#/api/get_hk_stock_real) |
| 港股行情 | 订阅港股指数实时行情通道 | `subscribe_hk_market_real` | — |
| 港股行情 | 获取港股指数实时行情 | `get_hk_market_real` | [在线测试](http://120.26.45.202/#/api/get_hk_market_real) |
| 港股行情 | 港股股票列表 | `get_hk_stock` | [在线测试](http://120.26.45.202/#/api/get_hk_stock) |
| 港股行情 | 港股个股历史日线 | `get_hk_stock_day_history` | [在线测试](http://120.26.45.202/#/api/get_hk_stock_day_history) |
| 港股行情 | 港股个股历史周线 | `get_hk_stock_week_history` | [在线测试](http://120.26.45.202/#/api/get_hk_stock_week_history) |
| 港股行情 | 港股个股历史月线 | `get_hk_stock_month_history` | [在线测试](http://120.26.45.202/#/api/get_hk_stock_month_history) |
| 港股行情 | 港股指数历史日线 | `get_hk_market_history` | [在线测试](http://120.26.45.202/#/api/get_hk_market_history) |
| 港股行情 | 港股指数历史周线 | `get_hk_market_week_history` | [在线测试](http://120.26.45.202/#/api/get_hk_market_week_history) |
| 港股行情 | 港股指数历史月线 | `get_hk_market_month_history` | [在线测试](http://120.26.45.202/#/api/get_hk_market_month_history) |
| 港股行情 | 港股主要财务指标 | `get_hk_stock_main_fin_data` | [在线测试](http://120.26.45.202/#/api/get_hk_stock_main_fin_data) |
| 港股行情 | 港股资产负债表 | `get_hk_stock_balance_sheet` | [在线测试](http://120.26.45.202/#/api/get_hk_stock_balance_sheet) |
| 港股行情 | 港股利润表 | `get_hk_stock_profit_statement` | [在线测试](http://120.26.45.202/#/api/get_hk_stock_profit_statement) |
| 港股行情 | 港股现金流表 | `get_hk_stock_cash_flow` | [在线测试](http://120.26.45.202/#/api/get_hk_stock_cash_flow) |
| 美股行情 | 获取美股指数实时行情 | `get_us_market_real` | [在线测试](http://120.26.45.202/#/api/get_us_market_real) |
| 美股行情 | 获取美股个股实时行情 | `get_us_stock_real` | [在线测试](http://120.26.45.202/#/api/get_us_stock_real) |
| 美股行情 | 订阅美股指数实时行情通道 | `subscribe_us_market_real` | — |
| 美股行情 | 订阅美股个股实时行情通道 | `subscribe_us_stock_real` | — |
| 数据源D | 概念板块列表 | `get_ch_concept_classified_source_d` | [在线测试](http://120.26.45.202/#/api/get_ch_concept_classified_source_d) |
| 数据源D | 概念板块实时行情 | `get_ch_concept_real_source_d` | [在线测试](http://120.26.45.202/#/api/get_ch_concept_real_source_d) |
| 数据源D | 概念板块日线 | `get_ch_concept_day_k_source_d` | [在线测试](http://120.26.45.202/#/api/get_ch_concept_day_k_source_d) |
| 数据源D | 行业板块列表 | `get_ch_industry_classified_source_d` | [在线测试](http://120.26.45.202/#/api/get_ch_industry_classified_source_d) |
| 数据源D | 行业板块实时行情 | `get_ch_industry_real_source_d` | [在线测试](http://120.26.45.202/#/api/get_ch_industry_real_source_d) |
| 数据源D | 行业板块日线 | `get_ch_industry_day_k_source_d` | [在线测试](http://120.26.45.202/#/api/get_ch_industry_day_k_source_d) |
| 数据源D | 地域板块列表 | `get_ch_region_classified_source_d` | [在线测试](http://120.26.45.202/#/api/get_ch_region_classified_source_d) |
| 数据源D | 地域板块实时行情 | `get_ch_region_real_source_d` | [在线测试](http://120.26.45.202/#/api/get_ch_region_real_source_d) |
| 数据源D | 地域板块日线 | `get_ch_region_day_k_source_d` | [在线测试](http://120.26.45.202/#/api/get_ch_region_day_k_source_d) |
| 数据源D | 主题板块列表 | `get_ch_strategy_classified_source_d` | [在线测试](http://120.26.45.202/#/api/get_ch_strategy_classified_source_d) |
| 数据源D | 主题板块实时行情 | `get_ch_strategy_real_source_d` | [在线测试](http://120.26.45.202/#/api/get_ch_strategy_real_source_d) |
| 数据源D | 主题板块日线 | `get_ch_strategy_day_k_source_d` | [在线测试](http://120.26.45.202/#/api/get_ch_strategy_day_k_source_d) |
| 数据源D | 订阅概念板块实时行情(数据源D) | `subscribe_ch_concept_real_source_d` | — |
| 数据源D | 订阅行业板块实时行情(数据源D) | `subscribe_ch_industry_real_source_d` | — |
| 数据源D | 订阅地域板块实时行情(数据源D) | `subscribe_ch_region_real_source_d` | — |
| 数据源D | 订阅主题板块实时行情(数据源D) | `subscribe_ch_strategy_real_source_d` | — |

## 汇总
- 目录条目：**260**
- 独立接口：**246**（14 个 Level2 接口跨分类挂载）
- 提供在线测试：**201**
- 类型分布（按目录条目）：request **189** / subscribe **34** / data **1**
- 覆盖市场：中国、美国、香港

## 接口返回字段详情

### 获取股票列表 — `get_ch_stock`
分类：个股数据

  - `name` (string)：股票名称
  - `total_shares` (number)：总股本(股)
  - `circulating_shares` (number)：流通股本(股)
  - `time_to_market` (string)：上市日期
  - `belong_hs300` (number)：是否属于沪深300 1 属于  0  不属于
  - `belong_rzrq` (number)：是否属于融资融券标的 1 属于  0  不属于
  - `belong_hsgt` (number)：是否属于沪深股通 1 属于  0  不属于
  - `is_st` (number)：是否是ST股票 1 属于  0  不属于
  - `code` (string)：股票代码
  - `today_dr` (integer)：今日是否除权除息（1 是 / 0 否）

### 每日ST股信息 — `get_ch_stock_st_history`
分类：个股数据

  - `reason` (string)：加ST/加*ST
  - `change_date` (string)：变更为ST股时间
  - `code` (string)：个股代码

### 订阅实时行情通道 — `subscribe_ch_stock_real`
分类：个股数据

  - `time` (string)：数据时间，格式 yyyy-MM-dd HH:mm:ss
  - `code` (string)：
  - `close` (number)：当前价（元）
  - `last_close` (number)：上个交易日收盘价（元）
  - `open` (number)：开盘价（元）
  - `high` (number)：最高价（元）
  - `low` (number)：最低价（元）
  - `volume` (integer)：成交量（手）
  - `amount` (number)：成交额（元）
  - `buy_five` (array<number>)：买五档价格
  - `buy_five_vol` (array<integer>)：买五档量
  - `sell_five` (array<number>)：卖五档价格
  - `sell_five_vol` (array<integer>)：卖五档量
  - `turnover` (number)：换手率（%）
  - `volume_ratio` (number)：量比
  - `bid_ask_ratio` (number)：委比（%）
  - `market_cap` (number)：总市值（元）
  - `float_cap` (number)：流通市值（元）
  - `dynamic_pe` (number)：动态市盈率
  - `static_pe` (number)：静态市盈率
  - `pb` (number)：市净率

### 订阅北证个股实时行情 — `subscribe_ch_bj_stock_real`
分类：个股数据

  - `time` (string)：数据时间，格式 yyyy-MM-dd HH:mm:ss
  - `close` (number)：当前价（元）
  - `open` (number)：开盘价（元）
  - `high` (number)：最高价（元）
  - `low` (number)：最低价（元）
  - `last_close` (number)：上个交易日收盘价（元）
  - `amount` (number)：成交额（元）
  - `volume` (number)：成交量（手）
  - `pre_volume` (number)：前成交量（手）
  - `buy_five` (array<number>)：买五档价格
  - `buy_five_vol` (array<number>)：买五档量
  - `sell_five` (array<number>)：卖五档价格
  - `sell_five_vol` (array<number>)：卖五档量
  - `turnover` (number)：换手率（%）
  - `volume_ratio` (number)：量比
  - `bid_ask_ratio` (number)：委比（%）
  - `market_cap` (number)：总市值（元）
  - `float_cap` (number)：流通市值（元）
  - `dynamic_pe` (number)：动态市盈率
  - `static_pe` (number)：静态市盈率
  - `pb` (number)：市净率
  - `sell_file_vol` (array<number>)：

### 获取所有个股实时行情 — `get_ch_stock_real`
分类：个股数据

  - `time` (string)：数据时间，格式 yyyy-MM-dd HH:mm:ss
  - `code` (string)：
  - `close` (number)：当前价（元）
  - `last_close` (number)：上个交易日收盘价（元）
  - `open` (number)：开盘价（元）
  - `high` (number)：最高价（元）
  - `low` (number)：最低价（元）
  - `volume` (integer)：成交量（手）
  - `amount` (number)：成交额（元）
  - `buy_five` (array<number>)：买五档价格
  - `buy_five_vol` (array<integer>)：买五档量
  - `sell_five` (array<number>)：卖五档价格
  - `sell_five_vol` (array<integer>)：卖五档量
  - `turnover` (number)：换手率（%）
  - `volume_ratio` (number)：量比
  - `bid_ask_ratio` (number)：委比（%）
  - `market_cap` (number)：总市值（元）
  - `float_cap` (number)：流通市值（元）
  - `dynamic_pe` (number)：动态市盈率
  - `static_pe` (number)：静态市盈率
  - `pb` (number)：市净率

### 获取单只个股实时行情 — `get_ch_one_stock_real`
分类：个股数据

  - `time` (string)：时间
  - `code` (string)：
  - `close` (number)：现价
  - `last_close` (number)：昨日收盘价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `low` (number)：今日最低价
  - `volume` (integer)：成交量(手)
  - `amount` (number)：成交额（万元）
  - `buy_five` (array<number>)：买五档价格
  - `buy_five_vol` (array<integer>)：买五档量
  - `sell_five` (array<number>)：卖五档价格
  - `sell_five_vol` (array<integer>)：卖五档量
  - `turnover` (number)：换手率
  - `volume_ratio` (number)：量比
  - `bid_ask_ratio` (number)：委比
  - `market_cap` (number)：总市值
  - `float_cap` (number)：流通市值
  - `dynamic_pe` (number)：动态市盈率
  - `static_pe` (number)：静态市盈率
  - `pb` (number)：市净率
  - `action_amount` (number)：当日竞价成交金额（万元）
  - `pre_action_amount` (number)：昨日竞价成交金额（万元）
  - `l2_vol_rise_speed` (number)：成交量涨速
  - `l2_total_buy_vol` (number)：买入委托总量
  - `l2_total_sell_vol` (number)：卖出委托总量
  - `l2_buy_cancel` (number)：撤销买入委托量
  - `l2_sell_cancel` (number)：撤销卖出委托量
  - `l2_deal_tick_num` (integer)：成交笔数
  - `l2_order_tick_num` (integer)：

### 个股实时分钟K线 — `get_ch_stock_minute_real`
分类：个股数据

  - `code` (string)：个股代码
  - `minutes` (string)：查询的分钟数
  - `date` (string)：日期
  - `data` (array)：分钟数据list，各个字段信息如下

### 个股1分钟数据 — `get_ch_stock_minute_history`
分类：个股数据

  - `code` (string)：个股代码
  - `data` (array<object>)：分钟数据list，各字段信息如下
      - `date_time` (string)：日期时间
      - `open` (number)：开盘价
      - `high` (number)：最高价
      - `low` (number)：最低价
      - `close` (number)：收盘价
      - `volume` (integer)：成交量（手）
      - `amount` (number)：成交额（元）
  - `date` (string)：查询的年月信息

### 个股分时图 — `get_ch_stock_time_line`
分类：个股数据

  - `time` (string)：时间
  - `price` (number)：价格
  - `avg_price` (number)：均价
  - `volume` (number)：成交量。单位：股

### 个股昨日分时图 — `get_ch_stock_time_line_yes`
分类：个股数据

  - `time` (string)：时间
  - `price` (number)：价格
  - `avg_price` (number)：成交均价
  - `volume` (number)：成交量。单位：股

### 个股五日分时 — `get_ch_stock_five_days_time_line`
分类：个股数据

  - `time` (string)：时间
  - `price` (number)：价格
  - `avg_price` (number)：均价
  - `volume` (number)：成交量。单位：股

### 个股竞价分时数据 — `get_ch_stock_auction_time_line`
分类：个股数据

  - `time` (string)：时间
  - `price` (number)：集合竞价撮合价
  - `mat` (number)：已匹配数量。单位：股
  - `unmat` (number)：未匹配数量。数值为正，有买单成交不了，买盘剩余。数值为负，有卖单成交不了，卖盘有剩余。单位：股

### 前复权日线 — `get_ch_stock_front_day_history`
分类：个股数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期

### 前复权周线 — `get_ch_stock_front_week_history`
分类：个股数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期
  - `trading_days` (number)：周期内交易天数

### 前复权月线 — `get_ch_stock_front_month_history`
分类：个股数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期
  - `trading_days` (number)：周期内交易天数

### 后复权日线 — `get_ch_stock_back_day_history`
分类：个股数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期

### 后复权周线 — `get_ch_stock_back_week_history`
分类：个股数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期
  - `trading_days` (number)：周期内交易天数

### 后复权月线 — `get_ch_stock_back_month_history`
分类：个股数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期
  - `trading_days` (number)：周期内交易天数

### 个股实时逐笔成交 — `get_ch_stock_transaction_real`
分类：个股数据

  - `code` (string)：个股代码
  - `date` (string)：日期
  - `data` (array<object>)：分笔数据，各字段信息如下
      - `time` (string)：成交时间
      - `price` (number)：成交价
      - `volume` (number)：成交量（手）
      - `buy_or_sell` (integer)：买卖方向（0=买盘，1=卖盘）

### 历史分笔 — `get_ch_stock_transaction_history`
分类：个股数据

  - `time` (string)：时间
  - `price` (number)：价格
  - `volume` (number)：成交量
  - `buy_or_sell` (integer)：买卖方向  0 买盘  1 卖盘

### 十大股东 — `get_ch_stock_ten_holders`
分类：个股数据

  - `report_name` (string)：报告期名称
  - `holders` (array<object>)：十大股东列表
      - `name` (string)：股东名称
      - `type` (string)：股东性质
      - `market_cap` (number)：期末参考市值(亿元)
      - `shares_held` (number)：持股数量(股)
      - `ownership_percent` (number)：持股比例
      - `share_type` (string)：股本性质
      - `shares_held_change` (number)：较上期持股变动数量(股)
      - `shares_held_change_percent` (number)：持股比例变动
  - `total_market_cap` (number)：十大股东期末持有总参考市值(亿元)
  - `total_shares_held` (number)：十大股东持股总量(股)
  - `total_ownership_percent` (number)：十大股东总持股比例

### 十大流通股东 — `get_ch_stock_ten_circulating_holders`
分类：个股数据

  - `report_name` (string)：报告期名称
  - `holders` (array<object>)：十大股东列表
      - `name` (string)：股东名称
      - `type` (string)：股东性质
      - `market_cap` (number)：期末参考市值(亿元)
      - `shares_held` (number)：持股数量(股)
      - `ownership_percent` (number)：持股比例
      - `share_type` (string)：股本性质
      - `shares_held_change` (number)：较上期持股变动数量(股)
      - `shares_held_change_percent` (number)：持股比例变动
  - `total_market_cap` (number)：十大股东期末持有总参考市值(亿元)
  - `total_shares_held` (number)：十大股东持股总量(股)
  - `total_ownership_percent` (number)：十大股东总持股比例

### 股东人数历史 — `get_ch_stock_share_holder`
分类：个股数据

  - `holder_count` (string)：股东人数(户)
  - `date` (string)：日期

### 个股除权除息历史 — `get_ch_stock_dividend_history`
分类：个股数据

  - `date` (string)：日期
  - `type` (integer)：类型 1 除权除息 2 扩/缩股 3 配股调整
  - `allotment` (number)：配股数量
  - `allo_price` (number)：配股价格
  - `bonus` (number)：红利 (元)
  - `share_bonus` (number)：送股数量

### 年度高送转/分红 — `get_ch_year_high_stock_dividend`
分类：个股数据

  - `code` (string)：股票代码
  - `name` (string)：股票名称
  - `cash_dividend` (number)：派现(每10股 元)
  - `recorde_date` (string)：股权登记日
  - `dps` (number)：每股收益(元)
  - `reps` (number)：每股未分配利润(元)
  - `crps` (number)：每股资本公积金(元)
  - `tag_date` (string)：公告日期
  - `report_type` (string)：公告类型
  - `capitalization_issue` (number)：转增(每10股)
  - `stock_dividend` (number)：送股(每10股)

### 年度解禁数据 — `get_ch_year_stock_lock_up`
分类：个股数据

  - `name` (string)：股票名称
  - `expiration_date` (string)：解禁日期
  - `expiration_count` (number)：解禁数量(万股)
  - `expiration_float_rate` (number)：解禁占已流通A股比例(%)
  - `expiration_total_rate` (number)：解禁占总股本比例(%)
  - `expiration_amount` (number)：解禁市值(万元)
  - `expiration_type` (string)：解禁类型
  - `code` (string)：个股代码

### 大宗交易历史 — `get_ch_stock_block_trading`
分类：个股数据

  - `price` (number)：成交价
  - `amount` (number)：成交金额(万元)
  - `date` (string)：日期

### 增减持历史 — `get_ch_stock_inc_or_dec`
分类：个股数据

  - `date` (string)：日期
  - `price` (number)：成交均价，如未披露价格，该值为0
  - `count` (string)：增减持数量(股)，负数表示减持

### 个股股本变化历史 — `get_ch_stock_share_capital`
分类：个股数据

  - `date` (string)：日期
  - `total_shares` (number)：总股本(股)
  - `circulating_shares` (number)：流通股本(股)

### 个股一致行动人信息 — `get_ch_stock_pacs`
分类：个股数据

  - `stock_code` (string)：股票代码
  - `dates` (array<string>)：日期列表

### 个股公告 — `get_ch_stock_announce`
分类：个股数据

  - `date` (string)：日期
  - `data` (list)：日内发布的公告列表数据
      - `ann_id` (string)：公告ID
      - `title` (string)：公告标题
      - `content` (string)：公告内容
      - `date_time` (string)：日期时间
  - `ann_id` (string)：公告ID
  - `title` (string)：公告标题
  - `content` (string)：公告内容

### 个股研报 — `get_ch_stock_research_report`
分类：个股数据

  - `date` (string)：日期
  - `reports` (array<object>)：当天发布的研报数据表
      - `title` (string)：研报名称
      - `org` (string)：研报发布机构名称
      - `analyst` (string)：研报分析员
      - `content` (string)：研报内容

### 历史暗盘资金 — `get_ch_stock_dark_rank_history`
分类：个股数据

  - `date` (string)：日期
  - `value` (array<object>)：个股列表
      - `code` (string)：个股代码
      - `name` (string)：个股名称
      - `amount` (number)：暗盘成交金额。单位：元

### 个股资金流明细历史 — `get_ch_stock_fund_flow_detail_history`
分类：个股数据

  - `date` (string)：日期
  - `change_percent` (number)：涨跌幅(%)
  - `turnover_amount` (number)：成交额(万元)
  - `main_net_inflow` (number)：主力净流入金额(万元)
  - `main_net_inflow_ratio` (number)：主力资金净流入比率(%)
  - `super_large_buy_amount` (number)：超大单买入金额(万元)
  - `super_large_buy_volume` (number)：超大单买入量(万股)
  - `super_large_buy_avg_price` (number)：超大单买入均价(元)
  - `super_large_sell_amount` (number)：超大单卖出金额(万元)
  - `super_large_sell_volume` (number)：超大单卖出量(万股)
  - `super_large_sell_avg_price` (number)：超大单卖出均价(元)
  - `super_large_net_buy_amount` (number)：超大单净买入金额(万元)
  - `large_buy_amount` (number)：大单买入金额(万元)
  - `large_buy_volume` (number)：大单买入量(万股)
  - `large_buy_avg_price` (number)：大单买入均价(元)
  - `large_sell_amount` (number)：大单卖出金额(万元)
  - `large_sell_volume` (number)：大单卖出量(万股)
  - `large_sell_avg_price` (number)：大单卖出均价(元)
  - `large_net_buy_amount` (number)：大单净买入金额(万元)
  - `medium_buy_amount` (number)：中单买入金额(万元)
  - `medium_buy_volume` (number)：中单买入量(万股)
  - `medium_buy_avg_price` (number)：中单买入均价(元)
  - `medium_sell_amount` (number)：中单卖出金额(万元)
  - `medium_sell_volume` (number)：中单卖出量(万股)
  - `medium_sell_avg_price` (number)：中单卖出均价(元)
  - `medium_net_buy_amount` (number)：中单净买入金额(万元)
  - `small_buy_amount` (number)：小单买入金额(万元)
  - `small_buy_volume` (number)：小单买入量(万股)
  - `small_buy_avg_price` (number)：小单买入均价(元)
  - `small_sell_amount` (number)：小单卖出金额(万元)
  - `small_sell_volume` (number)：小单卖出量(万股)
  - `small_sell_avg_price` (number)：小单卖出均价(元)
  - `small_net_buy_amount` (number)：小单净买入金额(万元)

### 1日融资买入排行 — `get_ch_rz_buy_1_day`
分类：个股数据

  - `date` (string)：日期
  - `data` (array<object>)：融资买入列表
      - `code` (string)：个股代码
      - `name` (string)：个股名称
      - `rz_amount` (number)：融资买入额（万元）
      - `rz_balance` (number)：融资余额（万元）

### 5日融资买入排行 — `get_ch_rz_buy_5_day`
分类：个股数据

  - `date` (string)：日期
  - `data` (array<object>)：融资买入列表(含code/name/rz_amount/rz_balance)
      - `code` (string)：股票代码
      - `name` (string)：股票名称
      - `buy_amount` (number)：融资净买入(万元)
      - `rz_balance` (number)：融资余额(万元)
      - `increase` (number)：增幅(%)
      - `float_cap_percent` (number)：占流通市值比例(%)
      - `margin_balance` (number)：两融余额(万元)

### 20日融资买入排行 — `get_ch_rz_buy_20_day`
分类：个股数据

  - `date` (string)：日期
  - `data` (array<object>)：融资买入列表(含code/name/rz_amount/rz_balance)
      - `code` (string)：股票代码
      - `name` (string)：股票名称
      - `buy_amount` (number)：融资净买入(万元)
      - `rz_balance` (number)：融资余额(万元)
      - `increase` (number)：增幅(%)
      - `float_cap_percent` (number)：占流通市值比例(%)
      - `margin_balance` (number)：两融余额(万元)

### 获取个股实时筹码峰数据 — `get_ch_stock_chip_data`
分类：个股数据

  - `close_profit` (number)：收盘获利比例。需要乘100变成百分比例
  - `avg_cost` (number)：收盘平均成本
  - `histogram` (object)：筹码峰价格，成交量等数据
      - `prices` (array<number>)：
      - `volumes` (array<integer>)：
      - `peak_price` (number)：
      - `peak_volume` (number)：
  - `summary` (object)：核心统计
      - `90` (array<object>)：90%筹码统计
          - `pricelist` (object)：
          - `jzd` (number)：
          - `cost50` (number)：
      - `70` (array<object>)：70%筹码统计
          - `pricelist` (object)：
          - `jzd` (number)：
          - `cost50` (number)：

### 日内实时暗盘资金 — `get_ch_stock_dark_rank`
分类：个股数据

  - `date` (string)：日期
  - `value` (array<object>)：个股列表
      - `code` (string)：个股代码
      - `name` (string)：个股名称
      - `amount` (number)：暗盘成交额。单元：元

### 主力评分数据 — `get_ch_stock_primer_info`
分类：个股数据

  - `total_score` (number)：综合评分
  - `score_change` (number)：评分较上一日变动
  - `stock_rank` (number)：评分打败股票比例
  - `score_msg` (string)：评分总结文字
  - `tomorrow_up_percent` (number)：次日上涨概率
  - `tomorrow_avg_zf` (number)：次日平均涨幅
  - `tomorrow_cal_count` (number)：次日信息计算样本数量
  - `next_five_up_percent` (number)：后5日上涨概率
  - `next_five_avg_zf` (number)：后5日均涨幅
  - `next_five_cal_count` (number)：后5日信息计算样本数量
  - `score_history` (array<object>)：评分历史数据
      - `date` (string)：日期
      - `score` (number)：当日评分
      - `price` (number)：当日价格
  - `primer_history` (array<object>)：主力成本历史
      - `date` (string)：日期
      - `participate` (number)：参与度
      - `msg` (string)：控盘状态描述
      - `cost` (number)：主力成本价
      - `cost_20` (number)：20日成本
      - `cost_60` (number)：60日成本
  - `focus` (array<object>)：市场关注数据
      - `date` (string)：日期
      - `focus` (number)：关注度
      - `price` (number)：当日价格
      - `focus_rank` (integer)：关注排名
      - `focus_total` (integer)：参与排名总数

### 人气排名数据 — `get_ch_stock_attention_tank`
分类：个股数据

  - `market_rank` (number)：全市场人气排名
  - `classified_rank` (number)：行业内人气排名
  - `date` (string)：日期

### 个股资金流 — `get_ch_stock_fund_flow`
分类：个股数据

  - `primer_amount_ratio` (number)：主力净流入占比
  - `xl_order_net_amount` (number)：超大单净额(元)
  - `xl_order_amount_ratio` (number)：超大单净额占比
  - `big_order_net_amount` (number)：大单净额(元)
  - `big_order_amount_ratio` (number)：大单净额占比
  - `medium_order_net_amount` (number)：中单净额(元)
  - `medium_order_amount_ratio` (number)：中单净额占比
  - `small_order_net_amount` (number)：小单净额(元)
  - `small_order_amount_ratio` (number)：小单净额占比
  - `primer_net_amount` (number)：主力净流入(元)

### 不复权日线 — `get_ch_stock_none_day_history`
分类：个股数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额（元）
  - `date` (string)：日期
  - `turnover` (number)：换手率（%）

### 订阅单只个股实时行情 — `subscribe_ch_stock_real_single`
分类：个股数据

  - `time` (string)：数据时间，格式 yyyy-MM-dd HH:mm:ss
  - `code` (string)：
  - `close` (number)：当前价（元）
  - `last_close` (number)：上个交易日收盘价（元）
  - `open` (number)：开盘价（元）
  - `high` (number)：最高价（元）
  - `low` (number)：最低价（元）
  - `volume` (integer)：成交量（手）
  - `amount` (number)：成交额（元）
  - `buy_five` (array<number>)：买五档价格
  - `buy_five_vol` (array<integer>)：买五档量
  - `sell_five` (array<number>)：卖五档价格
  - `sell_five_vol` (array<integer>)：卖五档量
  - `turnover` (number)：换手率（%）
  - `volume_ratio` (number)：量比
  - `bid_ask_ratio` (number)：委比（%）
  - `market_cap` (number)：总市值（元）
  - `float_cap` (number)：流通市值（元）
  - `dynamic_pe` (number)：动态市盈率
  - `static_pe` (number)：静态市盈率
  - `pb` (number)：市净率

### 批量订阅个股实时行情 — `subscribe_ch_stock_real_batch`
分类：个股数据

  - `time` (string)：数据时间，格式 yyyy-MM-dd HH:mm:ss
  - `code` (string)：
  - `close` (number)：当前价（元）
  - `last_close` (number)：上个交易日收盘价（元）
  - `open` (number)：开盘价（元）
  - `high` (number)：最高价（元）
  - `low` (number)：最低价（元）
  - `volume` (integer)：成交量（手）
  - `amount` (number)：成交额（元）
  - `buy_five` (array<number>)：买五档价格
  - `buy_five_vol` (array<integer>)：买五档量
  - `sell_five` (array<number>)：卖五档价格
  - `sell_five_vol` (array<integer>)：卖五档量
  - `turnover` (number)：换手率（%）
  - `volume_ratio` (number)：量比
  - `bid_ask_ratio` (number)：委比（%）
  - `market_cap` (number)：总市值（元）
  - `float_cap` (number)：流通市值（元）
  - `dynamic_pe` (number)：动态市盈率
  - `static_pe` (number)：静态市盈率
  - `pb` (number)：市净率

### 获取概念板块列表 — `get_ch_concept`
分类：板块数据

  - `name` (string)：板块名称
  - `stocks` (array<string>)：成分股股票代码列表
  - `code` (string)：概念板块对应的代码

### 获取行业板块列表 — `get_ch_industry`
分类：板块数据

  - `name` (string)：板块名称
  - `stocks` (array<string>)：成分股股票代码列表
  - `code` (string)：行业板块代码

### 订阅概念板块实时行情通道 — `subscribe_ch_concept_real`
分类：板块数据

  - `code` (string)：板块代码
  - `name` (string)：板块名称
  - `last_close` (number)：昨日收盘价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `close` (number)：现价
  - `low` (number)：最低价
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（万元）
  - `change` (number)：涨跌幅（%）
  - `date` (string)：日期
  - `time` (string)：时间
  - `up_count` (integer)：上涨数量
  - `down_count` (integer)：下跌数量
  - `limit_up_count` (integer)：涨停数量
  - `limit_down_count` (integer)：跌停数量

### 获取概念板块实时行情 — `get_ch_concept_real`
分类：板块数据

  - `code` (string)：板块代码
  - `name` (string)：板块名称
  - `last_close` (number)：昨日收盘价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `close` (number)：现价
  - `low` (number)：最低价
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（万元）
  - `change` (number)：涨跌幅（%）
  - `date` (string)：日期
  - `time` (string)：时间
  - `up_count` (integer)：上涨数量
  - `down_count` (integer)：下跌数量
  - `limit_up_count` (integer)：涨停数量
  - `limit_down_count` (integer)：跌停数量

### 订阅行业板块实时行情通道 — `subscribe_ch_industry_real`
分类：板块数据

  - `code` (string)：板块代码
  - `name` (string)：板块名称
  - `last_close` (number)：昨日收盘价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `close` (number)：现价
  - `low` (number)：最低价
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（万元）
  - `change` (number)：涨跌幅（%）
  - `date` (string)：日期
  - `time` (string)：时间
  - `up_count` (integer)：上涨数量
  - `down_count` (integer)：下跌数量
  - `limit_up_count` (integer)：涨停数量
  - `limit_down_count` (integer)：跌停数量

### 获取行业板块实时行情 — `get_ch_industry_real`
分类：板块数据

  - `code` (string)：板块代码
  - `name` (string)：板块名称
  - `last_close` (number)：昨日收盘价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `close` (number)：现价
  - `low` (number)：最低价
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（万元）
  - `change` (number)：涨跌幅（%）
  - `date` (string)：日期
  - `time` (string)：时间
  - `up_count` (integer)：上涨数量
  - `down_count` (integer)：下跌数量
  - `limit_up_count` (integer)：涨停数量
  - `limit_down_count` (integer)：跌停数量

### 概念板块日线 — `get_ch_concept_day_history`
分类：板块数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期

### 概念板块周线 — `get_ch_concept_week_history`
分类：板块数据

  - `date` (string)：日期
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `close` (number)：收盘价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)

### 概念板块月线 — `get_ch_concept_month_history`
分类：板块数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期
  - `trading_days` (number)：周期内交易天数

### 行业板块日线 — `get_ch_industry_day_history`
分类：板块数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期

### 行业板块周线 — `get_ch_industry_week_history`
分类：板块数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期
  - `trading_days` (number)：周期内交易天数

### 行业板块月线 — `get_ch_industry_month_history`
分类：板块数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期
  - `trading_days` (number)：周期内交易天数

### 获取A数据源概念板块列表 — `get_ch_sa_concept_list`
分类：板块数据

  - `name` (string)：板块名称
  - `code` (string)：概念板块对应的代码
  - `stocks` (array<string>)：成分股代码列表

### 获取A数据源概念板块实时行情 — `get_ch_sa_concept_real`
分类：板块数据

  - `code` (string)：板块代码
  - `name` (string)：板块名称
  - `open` (number)：今开
  - `last_close` (number)：昨收
  - `price` (number)：现价/最新价
  - `high` (number)：当日最高
  - `low` (number)：当日最低
  - `volume` (integer)：成交量（手）
  - `amount` (number)：成交额（元）
  - `date` (string)：行情日期
  - `time` (string)：行情时间

### 获取A数据源概念板块日K线 — `get_ch_sa_concept_day_k`
分类：板块数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期

### 订阅A概念板块实时行情 — `subscribe_ch_sa_concept_real`
分类：板块数据

  - `code` (string)：板块代码
  - `name` (string)：板块名称
  - `open` (number)：今开
  - `last_close` (number)：昨收
  - `price` (number)：现价/最新价
  - `high` (number)：当日最高
  - `low` (number)：当日最低
  - `volume` (integer)：成交量（手）
  - `amount` (number)：成交额（元）
  - `date` (string)：行情日期
  - `time` (string)：行情时间

### 获取A数据源行业板块列表 — `get_ch_sa_industry_list`
分类：板块数据

  - `name` (string)：板块名称
  - `code` (string)：行业板块代码
  - `stocks` (array<string>)：成分股代码列表

### 获取A数据源行业板块实时行情 — `get_ch_sa_industry_real`
分类：板块数据

  - `code` (string)：板块代码
  - `name` (string)：板块名称
  - `open` (number)：今开
  - `last_close` (number)：昨收
  - `price` (number)：现价/最新价
  - `high` (number)：当日最高
  - `low` (number)：当日最低
  - `volume` (integer)：成交量（手）
  - `amount` (number)：成交额（元）
  - `date` (string)：行情日期
  - `time` (string)：行情时间

### 获取A数据源行业板块日K线 — `get_ch_sa_industry_day_k`
分类：板块数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期

### 订阅A行业板块实时行情 — `subscribe_ch_sa_industry_real`
分类：板块数据

  - `code` (string)：板块代码
  - `name` (string)：板块名称
  - `open` (number)：今开
  - `last_close` (number)：昨收
  - `price` (number)：现价/最新价
  - `high` (number)：当日最高
  - `low` (number)：当日最低
  - `volume` (integer)：成交量（手）
  - `amount` (number)：成交额（元）
  - `date` (string)：行情日期
  - `time` (string)：行情时间

### 订阅A概念板块实时资金流 — `subscribe_ch_sa_concept_money_flow`
分类：板块数据

  - `code` (string)：板块代码
  - `time` (string)：数据时间
  - `mf_1d` (number)：当日主力净流入（元）
  - `sb_buy` (number)：超大单主动买入累计额（元）
  - `sb_sell` (number)：超大单主动卖出累计额（元）
  - `b_buy` (number)：大单主动买入累计额（元）
  - `b_sell` (number)：大单主动卖出累计额（元）
  - `m_buy` (number)：中单主动买入累计额（元）
  - `m_sell` (number)：中单主动卖出累计额（元）
  - `s_buy` (number)：小单主动买入累计额（元）
  - `s_sell` (number)：小单主动卖出累计额（元）
  - `pct_1d` (number)：当日主力净流速（%）
  - `pct_3d` (number)：近3日主力净流速（%）
  - `pct_5d` (number)：近5日主力净流速（%）
  - `pct_10d` (number)：近10日主力净流速（%）
  - `pct_20d` (number)：近20日主力净流速（%）

### 订阅A行业板块实时资金流 — `subscribe_ch_sa_industry_money_flow`
分类：板块数据

  - `code` (string)：板块代码
  - `time` (string)：数据时间
  - `mf_1d` (number)：当日主力净流入（元）
  - `sb_buy` (number)：超大单主动买入累计额（元）
  - `sb_sell` (number)：超大单主动卖出累计额（元）
  - `b_buy` (number)：大单主动买入累计额（元）
  - `b_sell` (number)：大单主动卖出累计额（元）
  - `m_buy` (number)：中单主动买入累计额（元）
  - `m_sell` (number)：中单主动卖出累计额（元）
  - `s_buy` (number)：小单主动买入累计额（元）
  - `s_sell` (number)：小单主动卖出累计额（元）
  - `pct_1d` (number)：当日主力净流速（%）
  - `pct_3d` (number)：近3日主力净流速（%）
  - `pct_5d` (number)：近5日主力净流速（%）
  - `pct_10d` (number)：近10日主力净流速（%）
  - `pct_20d` (number)：近20日主力净流速（%）

### 指数日线 — `get_ch_market_day_history`
分类：指数数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期

### 指数周线 — `get_ch_market_week_history`
分类：指数数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期
  - `trading_days` (integer)：周期内交易天数

### 指数月线 — `get_ch_market_month_history`
分类：指数数据

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期
  - `trading_days` (integer)：周期内交易天数

### 沪深300成分股权重 — `get_ch_hs300_constituent_weight_history`
分类：指数数据

  - `date` (string)：日期
  - `stocks` (array<object>)：成分股列表
      - `code` (string)：个股代码
      - `weight` (number)：权重

### 上证50成分股权重 — `get_ch_sz50_constituent_weight_history`
分类：指数数据

  - `weight` (number)：权重数值
  - `code` (string)：个股代码
  - `date` (string)：日期
  - `stocks` (array<object>)：成分股列表(含code/weight)
      - `code` (string)：个股代码
      - `weight` (number)：权重数值

### 中证500成分股权重 — `get_ch_zz500_constituent_weight_history`
分类：指数数据

  - `weight` (number)：权重数值
  - `code` (string)：个股代码
  - `date` (string)：日期
  - `stocks` (array<object>)：成分股列表(含code/weight)
      - `code` (string)：个股代码
      - `weight` (number)：权重数值

### 中证1000成分股权重 — `get_ch_zz1000_constituent_weight_history`
分类：指数数据

  - `weight` (number)：权重数值
  - `code` (string)：个股代码
  - `date` (string)：日期
  - `stocks` (array<object>)：成分股列表(含code/weight)
      - `code` (string)：个股代码
      - `weight` (number)：权重数值

### 涨跌停数量历史 — `get_ch_limit_up_down`
分类：指数数据

  - `limit_up` (number)：涨停数量
  - `limit_down` (number)：跌停数量
  - `touch_limit_up` (number)：触及涨停数量
  - `limit_up_percent` (number)：涨停封板率
  - `date` (string)：日期

### 交易日涨跌分布时序数据 — `get_ch_zd_map_history`
分类：指数数据

  - `time` (string)：时间
  - `up_7_10` (integer)：涨幅7%~10%
  - `up_2_5` (integer)：涨幅2%~5%
  - `up_0_2` (integer)：涨幅0%~2%
  - `flat` (integer)：平盘
  - `down_0_2` (integer)：跌幅0%~2%
  - `down_2_5` (integer)：跌幅2%~5%
  - `down_5_7` (integer)：跌幅5%~7%
  - `down_7_10` (integer)：跌幅7%~10%
  - `up_over_10` (integer)：涨幅>10%
  - `up_5_7` (integer)：涨幅5%~7%
  - `down_over_10` (integer)：跌幅>10%

### 涨停股历史数据 — `get_ch_zt_stock_history`
分类：指数数据

  - `date` (string)：日期
  - `stocks` (array<object>)：涨停股列表
      - `code` (string)：个股代码
      - `name` (string)：个股名称
      - `hf_flag` (integer)：是否开板回封。1 代表是，0 代表非
      - `lb_flag` (integer)：是否为连板股。1代表是，0 代表非
      - `price` (number)：当前价格
      - `zf` (number)：当前涨幅
      - `sw_classified` (string)：个股所属申万二级行业分类
      - `first_up_time` (string)：首次封板时间
      - `fb_volume` (integer)：封板量
      - `fb_amount` (number)：封板金额
      - `turn` (number)：当天换手率
      - `cir_value` (number)：当天流通市值
      - `ai_content` (string)：AI 解读涨停原因

### 交易日涨停股信息 — `get_ch_lb_stock_history`
分类：指数数据

  - `today_lb_ratio` (number)：当日连板晋级率
  - `stocks` (array<object>)：涨停个股列表
      - `name` (string)：个股名称
      - `code` (string)：个股代码
      - `lb_days` (integer)：连板天数

### 龙虎榜数据 — `get_lhb_data`
分类：指数数据

  - `name` (string)：个股名称
  - `code` (string)：个股代码
  - `lhb_net_amount` (number)：龙虎榜净买额(元)
  - `lhb_buy_amount` (number)：龙虎榜买入额(元)
  - `lhb_sell_amount` (number)：龙虎榜卖出额(元)
  - `lhb_deal_amount` (number)：龙虎榜成交额(元)
  - `amount` (number)：今日总成交额
  - `net_amount_ratio` (number)：净买额占成交额比例
  - `deal_amount_ratio` (number)：龙虎榜成交金额占总成交额比例
  - `reason` (string)：上榜原因
  - `buy_seat` (array<object>)：买入席位信息
      - `name` (string)：营业部名称
      - `buy_amount` (number)：买入金额
      - `buy_amount_ratio` (number)：买入占比
      - `sell_amount` (number)：卖出金额
      - `sell_amount_ratio` (number)：卖出占比
      - `net_amount` (number)：净买额
  - `sell_seat` (array<object>)：卖出席位信息
      - `name` (string)：营业部名称
      - `buy_amount` (number)：买入金额
      - `buy_amount_ratio` (number)：买入占比
      - `sell_amount` (number)：卖出金额
      - `sell_amount_ratio` (number)：卖出占比
      - `net_amount` (number)：净买额

### 交易日涨跌停时序数据 — `get_ch_limit_up_down_history`
分类：指数数据

  - `date` (string)：日期
  - `rise` (number)：涨停数量
  - `fall` (number)：跌停数量
  - `zhaban` (number)：炸板数量
  - `nonword` (number)：非一字涨停数量
  - `tradetime` (string)：时间

### 上交所每日统计信息 — `get_sh_market_daily_info`
分类：指数数据

  - `a_stock` (dict)：上证A股信息字典，各字段信息如下
      - `total_value` (number)：总市值(亿元)
      - `trade_vol` (number)：成交量(亿股)
      - `avg_pe` (number)：平均市盈率(倍)
      - `total_to_rate` (number)：换手率(%)
      - `nego_to_rate` (number)：流通换手率(%)
      - `trade_amt` (number)：成交金额(亿元)
      - `nego_value` (number)：流通市值(亿元)
      - `list_num` (number)：股票数
  - `b_stock` (dict)：上证B股信息字典，字段信息同a_stock
      - `total_value` (number)：总市值(亿元)
      - `trade_vol` (number)：成交量(亿股)
      - `avg_pe` (number)：平均市盈率(倍)
      - `total_to_rate` (number)：换手率(%)
      - `nego_to_rate` (number)：流通换手率(%)
      - `trade_amt` (number)：成交金额(亿元)
      - `nego_value` (number)：流通市值(亿元)
      - `list_num` (integer)：股票数
  - `kcb_stock` (dict)：科创板信息字典，字典信息同a_stock
      - `total_value` (number)：总市值(亿元)
      - `trade_vol` (number)：成交量(亿股)
      - `avg_pe` (number)：平均市盈率(倍)
      - `total_to_rate` (number)：换手率(%)
      - `nego_to_rate` (number)：流通换手率(%)
      - `trade_amt` (number)：成交金额(亿元)
      - `nego_value` (number)：流通市值(亿元)
      - `list_num` (integer)：股票数
  - `market` (dict)：上海证券交易所总体字典，字典信息同a_stock
      - `total_value` (number)：总市值(亿元)
      - `trade_vol` (number)：成交量(亿股)
      - `avg_pe` (number)：平均市盈率(倍)
      - `total_to_rate` (number)：换手率(%)
      - `nego_to_rate` (number)：流通换手率(%)
      - `trade_amt` (number)：成交金额(亿元)
      - `nego_value` (number)：流通市值(亿元)
      - `list_num` (integer)：股票数
  - `date` (string)：日期

### 上交所每周统计信息 — `get_sh_market_week_info`
分类：指数数据

  - `begin_date` (string)：周期开始日期
  - `end_date` (string)：周期结束日期
  - `query_date` (string)：查询日期

### 上交所每月统计信息 — `get_sh_market_month_info`
分类：指数数据

  - `a_stock` (dict)：上证A股信息字典，各字段信息如下
      - `low_vol` (number)：最低成交量(亿股)
      - `low_vol_date` (string)：最低成交量日期
      - `low_amt` (number)：最低成交金额(亿元)
      - `low_amt_date` (string)：最低成交金额日期
      - `avg_pe_rate` (number)：平均市盈率(倍)
      - `trade_amt` (number)：成交金额(亿元)
      - `list_num` (number)：股票数量
      - `high_amt` (number)：最高成交金额(亿元)
      - `high_amt_date` (number)：最高成交金额日期
      - `high_vol` (number)：最高成交量(亿股)
      - `high_vol_date` (string)：最高成交量日期
      - `total_value` (number)：市价总值(亿元)
      - `trade_vol` (number)：成交量(亿股)
      - `total_to_rate` (number)：换手率(%)
      - `nego_value` (number)：流通市值(亿元)
      - `trade_days` (number)：交易天数
      - `to_rate` (number)：流通换手率(%)
  - `b_stock` (dict)：上证B股信息字典，字段信息同a_stock
      - `low_vol` (number)：最低成交量(亿股)
      - `low_vol_date` (string)：最低成交量日期
      - `low_amt` (number)：最低成交金额(亿元)
      - `low_amt_date` (string)：最低成交金额日期
      - `avg_pe_rate` (number)：平均市盈率(倍)
      - `trade_amt` (number)：成交金额(亿元)
      - `list_num` (integer)：股票数量
      - `high_amt` (number)：最高成交金额(亿元)
      - `high_amt_date` (string)：最高成交金额日期
      - `high_vol` (number)：最高成交量(亿股)
      - `high_vol_date` (string)：最高成交量日期
      - `total_value` (number)：市价总值(亿元)
      - `trade_vol` (number)：成交量(亿股)
      - `total_to_rate` (number)：换手率(%)
      - `nego_value` (number)：流通市值(亿元)
      - `trade_days` (integer)：交易天数
      - `to_rate` (number)：流通换手率(%)
  - `kcb_stock` (dict)：科创板信息字典，字典信息同a_stock
      - `low_vol` (number)：最低成交量(亿股)
      - `low_vol_date` (string)：最低成交量日期
      - `low_amt` (number)：最低成交金额(亿元)
      - `low_amt_date` (string)：最低成交金额日期
      - `avg_pe_rate` (number)：平均市盈率(倍)
      - `trade_amt` (number)：成交金额(亿元)
      - `list_num` (integer)：股票数量
      - `high_amt` (number)：最高成交金额(亿元)
      - `high_amt_date` (string)：最高成交金额日期
      - `high_vol` (number)：最高成交量(亿股)
      - `high_vol_date` (string)：最高成交量日期
      - `total_value` (number)：市价总值(亿元)
      - `trade_vol` (number)：成交量(亿股)
      - `total_to_rate` (number)：换手率(%)
      - `nego_value` (number)：流通市值(亿元)
      - `trade_days` (integer)：交易天数
      - `to_rate` (number)：流通换手率(%)
  - `market` (dict)：上海证券交易所总体字典，字典信息同a_stock
      - `low_vol` (number)：最低成交量(亿股)
      - `low_vol_date` (string)：最低成交量日期
      - `low_amt` (number)：最低成交金额(亿元)
      - `low_amt_date` (string)：最低成交金额日期
      - `avg_pe_rate` (number)：平均市盈率(倍)
      - `trade_amt` (number)：成交金额(亿元)
      - `list_num` (integer)：股票数量
      - `high_amt` (number)：最高成交金额(亿元)
      - `high_amt_date` (string)：最高成交金额日期
      - `high_vol` (number)：最高成交量(亿股)
      - `high_vol_date` (string)：最高成交量日期
      - `total_value` (number)：市价总值(亿元)
      - `trade_vol` (number)：成交量(亿股)
      - `total_to_rate` (number)：换手率(%)
      - `nego_value` (number)：流通市值(亿元)
      - `trade_days` (integer)：交易天数
      - `to_rate` (number)：流通换手率(%)
  - `date` ()：日期
  - `query_date` (string)：

### 交易日全天成交额数据 — `get_ch_market_amount_curve_history`
分类：指数数据

  - `time` (string)：时间
  - `amount` (number)：成交额

### 全市场PE/PB 日数据历史 — `get_ch_market_pe_pb_day_history`
分类：指数数据

  - `date` (string)：日期
  - `pe` (number)：市场市盈率(不包含亏损股)
  - `pe_loss` (number)：市场市盈率(包含亏损股)
  - `pb` (number)：市场市净率

### 全市场PE/PB 月数据历史 — `get_ch_market_pe_pb_month_history`
分类：指数数据

  - `date` (string)：日期
  - `pe` (number)：市场市盈率(不包含亏损股)
  - `pe_loss` (number)：市场市盈率(包含亏损股)
  - `pb` (number)：市场市净率

### 市场每个交易日涨跌平数量 — `get_ch_day_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 上证A股每个交易日涨跌平数量 — `get_ch_sh_day_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 深圳A股每个交易日涨跌平数量 — `get_ch_sz_day_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 创业板每个交易日涨跌平数量 — `get_ch_cyb_day_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 科创板每个交易日涨跌平数量 — `get_ch_kcb_day_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 北证每个交易日涨跌平数量 — `get_ch_bj_day_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 市场每个交易周涨跌平数量 — `get_ch_week_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (integer)：上涨数量
  - `xd` (integer)：下跌数量
  - `pp` (integer)：平盘数量

### 上证A股每个交易周涨跌平数量 — `get_ch_sh_week_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨
  - `xd` (number)：下跌
  - `pp` (number)：平盘

### 深圳A股每个交易周涨跌平数量 — `get_ch_sz_week_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 创业板每个交易周涨跌平数量 — `get_ch_cyb_week_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 科创板每个交易周涨跌平数量 — `get_ch_kcb_week_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 北证每个交易周涨跌平数量 — `get_ch_bj_week_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 市场每个交易月涨跌平数量 — `get_ch_month_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 上证A股每个交易月涨跌平数量 — `get_ch_sh_month_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 深圳A股每个交易月涨跌平数量 — `get_ch_sz_month_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 创业板每个交易月涨跌平数量 — `get_ch_cyb_month_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 科创板每个交易月涨跌平数量 — `get_ch_kcb_month_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 北证每个交易月涨跌平数量 — `get_ch_bj_month_zd_count_history`
分类：指数数据

  - `date` (string)：日期
  - `sz` (number)：上涨数量
  - `xd` (number)：下跌数量
  - `pp` (number)：平盘数量

### 订阅指数实时行情通道 — `subscribe_ch_market_real`
分类：指数数据

  - `code` (string)：指数代码
  - `name` (string)：指数名称
  - `last_close` (number)：昨日收盘价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `close` (number)：现价
  - `low` (number)：最低价
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（万元）
  - `change` (number)：涨跌幅（%）
  - `date` (string)：日期
  - `time` (string)：时间
  - `up_count` (integer)：上涨数量
  - `down_count` (integer)：下跌数量

### 获取指数实时行情 — `get_ch_market_real`
分类：指数数据

  - `code` (string)：指数代码
  - `name` (string)：指数名称
  - `last_close` (number)：昨日收盘价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `close` (number)：现价
  - `low` (number)：最低价
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（万元）
  - `change` (number)：涨跌幅（%）
  - `date` (string)：日期
  - `time` (string)：时间
  - `up_count` (integer)：上涨数量
  - `down_count` (integer)：下跌数量

### 市场实时涨跌停数量 — `get_ch_today_limit_up_down`
分类：指数数据

  - `date` (string)：日期 (YYYY-MM-DD)
  - `rise` (integer)：涨停家数
  - `fall` (integer)：跌停家数
  - `zhaban` (integer)：炸板数
  - `nonword` (integer)：非一字板涨停数
  - `tradetime` (string)：时间点

### 市场实时涨跌分布时序数据 — `get_ch_market_zd_map`
分类：指数数据

  - `time` (string)：时间
  - `up_over_10` (number)：涨幅>10%
  - `up_7_10` (number)：涨幅7%~10%
  - `up_5_7` (number)：涨幅5%~7%
  - `up_2_5` (number)：涨幅2%~5%
  - `up_0_2` (number)：涨幅0%~2%
  - `flat` (number)：平盘
  - `down_0_2` (number)：跌幅0%~2%
  - `down_2_5` (number)：跌幅2%~5%
  - `down_5_7` (number)：跌幅5%~7%
  - `down_7_10` (number)：跌幅7%~10%
  - `down_over_10` (number)：跌幅>10%

### 涨停股实时信息 — `get_ch_today_zt_stock`
分类：指数数据

  - `date` (string)：日期
  - `stocks` (array<object>)：涨停股列表
      - `code` (string)：个股代码
      - `name` (string)：个股名称
      - `hf_flag` (integer)：是否开板回封。1 代表是，0 代表非
      - `price` (number)：当前价格
      - `zf` (number)：当前涨幅
      - `sw_classified` (string)：个股所属申万二级行业分类
      - `first_up_time` (string)：首次封板时间
      - `fb_volume` (integer)：封板量
      - `fb_amount` (number)：封板金额
      - `turn` (number)：当天换手率
      - `cir_value` (number)：当天流通市值
      - `ai_content` (string)：AI 解读涨停原因
      - `lb_flag` (integer)：是否为连板股。1代表是，0 代表非

### 市场实时涨停股列表 — `get_ch_today_lb_stock`
分类：指数数据

  - `update_time` (string)：时间
  - `yes_lb_ratio` (integer)：昨日连板晋级率
  - `today_lb_ratio` (integer)：今日连板晋级率
  - `stocks` (array<object>)：涨停股列表
      - `lbdays` (integer)：上榜天数
      - `code` (string)：个股代码
      - `name` (string)：个股名称

### 市场全天实时成交额 — `get_ch_market_amount_curve`
分类：指数数据

  - `today` (array<object>)：当日成交额数据
      - `time` (string)：时间
      - `amount` (integer)：成交额
  - `yesterday` (array<object>)：昨日全天成交额数据
      - `time` (string)：时间
      - `amount` (integer)：成交额

### 获取融资融券余额 — `get_rzrq_balance`
分类：指数数据

  - `date` (string)：日期
  - `rz_balance` (number)：融资余额(万元)
  - `rq_balance` (number)：融券余额(万元)

### 全市场买卖对比 — `get_ch_all_market_bear_compare`
分类：指数数据

  - `tradetime` (string)：时间
  - `bid` (number)：买一金额
  - `ask` (number)：卖一金额

### 上证买卖对比 — `get_ch_sh_market_bear_compare`
分类：指数数据

  - `tradetime` (string)：时间
  - `bid` (number)：买一金额
  - `ask` (number)：卖一金额

### 深证买卖对比 — `get_ch_sz_market_bear_compare`
分类：指数数据

  - `tradetime` (string)：时间
  - `bid` (number)：买一金额
  - `ask` (number)：卖一金额

### 创业板买卖对比 — `get_ch_cyb_market_bear_compare`
分类：指数数据

  - `tradetime` (string)：时间
  - `bid` (number)：买一金额
  - `ask` (number)：卖一金额

### 科创板买卖对比 — `get_ch_kcb_market_bear_compare`
分类：指数数据

  - `tradetime` (string)：时间
  - `bid` (number)：买一金额
  - `ask` (number)：卖一金额

### 北证买卖对比 — `get_ch_bj_market_bear_compare`
分类：指数数据

  - `tradetime` (string)：时间
  - `bid` (number)：买一金额
  - `ask` (number)：卖一金额

### 市场资金流历史 — `get_ch_market_fund_flow`
分类：指数数据

  - `xl_order_net_amount` (number)：超大单净额(元)
  - `big_order_net_amount` (number)：大单净额(元)
  - `medium_order_net_amount` (number)：中单净额(元)
  - `small_order_net_amount` (number)：小单净额(元)
  - `primer_amount_ratio` (number)：主力净流入占比
  - `xl_order_amount_ratio` (number)：超大单净额占比
  - `big_order_amount_ratio` (number)：大单净额占比
  - `medium_order_amount_ratio` (number)：中单净额占比
  - `small_order_amount_ratio` (number)：小单净额占比
  - `primer_net_amount` (number)：主机净额

### A股交易日历 — `get_ch_calendar`
分类：指数数据

  - `date` (string)：日期 YYYY-MM-DD
  - `is_open` (number)：是否交易日：1=开市，0=休市

### 南向资金（港股通） — `get_south_bound`
分类：指数数据

  - `date` (string)：数据日期 YYYY-MM-DD
  - `update_time` (string)：快照更新时间 HH:MM:SS
  - `total` (object)：南向合计
      - `buy` (number)：两通道买入额之和（元）
      - `sell` (number)：两通道卖出额之和（元）
      - `net` (number)：合计净买入（元）
      - `turnover` (number)：合计买卖总成交额（元）
  - `channels` (object)：分通道数据
      - `SH_SB` (object)：港股通（沪）
          - `name` (string)：通道中文名
          - `buy` (number)：该通道当日累计买入额（元）
          - `sell` (number)：该通道当日累计卖出额（元）
          - `net` (number)：该通道净买入（元）
          - `turnover` (number)：该通道买卖总成交额（元）
          - `time` (string)：该通道快照更新时间
          - `inflow_text` (string)：首页原始文字，该通道净流入
          - `quota` (string)：额度状态文字
      - `SZ_SB` (object)：港股通（深）
          - `name` (string)：通道中文名
          - `buy` (number)：该通道当日累计买入额（元）
          - `sell` (number)：该通道当日累计卖出额（元）
          - `net` (number)：该通道净买入（元）
          - `turnover` (number)：该通道买卖总成交额（元）
          - `time` (string)：该通道快照更新时间
          - `inflow_text` (string)：首页原始文字，该通道净流入
          - `quota` (string)：额度状态文字
  - `minline` (object)：分时序列
      - `SH_SB` (array<object>)：港股通（沪）分时序列
          - `time` (string)：时间点 HH:MM:SS
          - `buy` (number)：当日累计买入额（元）
          - `sell` (number)：当日累计卖出额（元）
          - `net` (number)：累计净买入（元）
      - `SZ_SB` (array<object>)：港股通（深）分时序列
          - `time` (string)：时间点 HH:MM:SS
          - `buy` (number)：当日累计买入额（元）
          - `sell` (number)：当日累计卖出额（元）
          - `net` (number)：累计净买入（元）

### 订阅Level2实时数据通道 — `subscribe_ch_l2_data_real`
分类：Level2数据

  - `action_amount` (number)：当日竞价成交金额（万元）
  - `pre_action_amount` (number)：昨日竞价成交金额（万元）
  - `l2_vol_rise_speed` (number)：成交量涨速
  - `l2_total_buy_vol` (number)：买入委托总量
  - `l2_total_sell_vol` (number)：卖出委托总量
  - `l2_buy_cancel` (number)：撤销的买入委托总量
  - `l2_sell_cancel` (number)：撤销的卖出委托总量
  - `l2_deal_tick_num` (integer)：成交笔数
  - `l2_order_tick_num` (integer)：委托笔数
  - `inst_aggressive_buy_amount` (number)：主力主动净买额（万元）
  - `inst_net_amount` (number)：主力净流入金额（万元）
  - `zt_price` (string)：
  - `dt_price` (string)：

### 获取Level2实时数据 — `get_ch_l2_data_cur_real`
分类：Level2数据

  - `action_amount` (number)：当日竞价成交金额（万元）
  - `pre_action_amount` (number)：昨日竞价成交金额（万元）
  - `l2_vol_rise_speed` (number)：成交量涨速
  - `l2_total_buy_vol` (number)：买入委托总量
  - `l2_total_sell_vol` (number)：卖出委托总量
  - `l2_buy_cancel` (number)：撤销的买入委托总量
  - `l2_sell_cancel` (number)：撤销的卖出委托总量
  - `l2_deal_tick_num` (integer)：成交笔数
  - `l2_order_tick_num` (integer)：委托笔数
  - `inst_aggressive_buy_amount` (number)：主力主动净买额（万元）
  - `inst_net_amount` (number)：主力净流入金额（万元）
  - `zt_price` (string)：
  - `dt_price` (string)：

### 订阅大单数据(DDE)通道 — `subscribe_ch_ddx_data_real`
分类：Level2数据

  - `ddx` (number)：当日DDX（大单动向）
  - `ddy` (number)：当日DDY（涨跌动因）
  - `ddz` (number)：当日DDZ（大单差分）
  - `ddx_positive_in_five` (number)：5日内DDX为正的天数
  - `ddx_positive_in_ten` (number)：10日内DDX为正的天数
  - `ddx_inc_days` (number)：DDX连续递增天数
  - `ddx_positive_continue_days` (number)：DDX连续为正的天数
  - `bbd_amount` (number)：大单净额（万元）
  - `sell_odd` (integer)：卖出单数
  - `buy_odd` (integer)：买入单数
  - `odd_ratio` (number)：单数比（卖出单数/买入单数）
  - `big_odd_ratio` (number)：大单单差（大单买入占比 - 大单卖出占比）
  - `big_odd_buy_ratio` (number)：大单买入金额占总成交额比例
  - `big_odd_sell_ratio` (number)：大单卖出金额占总成交额比例
  - `medium_odd_ratio` (number)：中单单差（中单买入占比 - 中单卖出占比）
  - `small_odd_ratio` (number)：小单单差（小单买入占比 - 小单卖出占比）
  - `small_odd_buy_ratio` (number)：小单买入金额占总成交额比例
  - `small_odd_sell_ratio` (number)：小单卖出金额占总成交额比例
  - `xl_odd_ratio` (number)：超大单单差（超大单买入占比 - 超大单卖出占比）
  - `xl_odd_buy_ratio` (number)：超大单买入金额占总成交额比例
  - `xl_odd_sell_ratio` (number)：超大单卖出金额占总成交额比例

### 获取大单数据(DDE) — `get_ch_ddx_data_cur_real`
分类：Level2数据

  - `ddx` (number)：当日DDX（大单动向）
  - `ddy` (number)：当日DDY（涨跌动因）
  - `ddz` (number)：当日DDZ（大单差分）
  - `ddx_positive_in_five` (number)：5日内DDX为正的天数
  - `ddx_positive_in_ten` (number)：10日内DDX为正的天数
  - `ddx_inc_days` (number)：DDX连续递增天数
  - `ddx_positive_continue_days` (number)：DDX连续为正的天数
  - `bbd_amount` (number)：大单净额（万元）
  - `sell_odd` (integer)：卖出单数
  - `buy_odd` (integer)：买入单数
  - `odd_ratio` (number)：单数比（卖出单数/买入单数）
  - `big_odd_ratio` (number)：大单单差（大单买入占比 - 大单卖出占比）
  - `big_odd_buy_ratio` (number)：大单买入金额占总成交额比例
  - `big_odd_sell_ratio` (number)：大单卖出金额占总成交额比例
  - `medium_odd_ratio` (number)：中单单差（中单买入占比 - 中单卖出占比）
  - `small_odd_ratio` (number)：小单单差（小单买入占比 - 小单卖出占比）
  - `small_odd_buy_ratio` (number)：小单买入金额占总成交额比例
  - `small_odd_sell_ratio` (number)：小单卖出金额占总成交额比例
  - `xl_odd_ratio` (number)：超大单单差（超大单买入占比 - 超大单卖出占比）
  - `xl_odd_buy_ratio` (number)：超大单买入金额占总成交额比例
  - `xl_odd_sell_ratio` (number)：超大单卖出金额占总成交额比例

### 获取个股历史大单历史数据 — `get_ch_stock_ddx_history`
分类：Level2数据

  - `ddx` (number)：当天ddx
  - `ddy` (number)：当天ddy
  - `ddz` (number)：当天ddz
  - `ddx_positive_in_five` (number)：5日内 DDX 为正的天数
  - `ddx_positive_in_ten` (number)：10日内 DDX 为正的天数
  - `ddx_positive_continue_days` (number)：ddx 连续为正的天数
  - `ddx_inc_days` (number)：ddx 连续递增天数
  - `bbd_amount` (number)：大单净额(万元)
  - `sell_odd` (integer)：卖出单数
  - `buy_odd` (integer)：买入单数
  - `odd_ratio` (number)：单数比  卖出单数/买入单数
  - `xl_odd_ratio` (number)：超大单单差   超大单买入占比 - 超大单卖出占比
  - `xl_odd_buy_ratio` (number)：超大单买入金额占总成交额比例
  - `xl_odd_sell_ratio` (number)：超大单卖出金额占总成交额比例
  - `big_odd_ratio` (number)：大单单差   大单买入占比 - 大单卖出占比
  - `big_odd_buy_ratio` (number)：大单买入金额占总成交额比例
  - `big_odd_sell_ratio` (number)：大单卖出金额占总成交额比例
  - `medium_odd_ratio` (number)：中单单差   中单买入占比 - 中单卖出占比
  - `small_odd_ratio` (number)：小单单差   小单买入占比 - 小单卖出占比
  - `small_odd_buy_ratio` (number)：小单买入金额占总成交额比例
  - `small_odd_sell_ratio` (number)：小单卖出金额占总成交额比例

### 个股DDE实时数据 — `get_ch_stock_ea_dde`
分类：Level2数据

  - `code` (string)：个股代码
  - `name` (string)：个股名称
  - `today_ddx` (number)：当天ddx 数值
  - `today_ddy` (number)：当天ddy 数值
  - `today_ddz` (number)：当天ddz 数据
  - `five_ddx` (number)：近五日ddx
  - `five_ddy` (number)：近五日ddy
  - `ten_ddx` (number)：近十日ddx
  - `ten_ddy` (number)：近十日ddy
  - `red_in_five` (number)：近五日ddx 为正的天数
  - `red_in_ten` (number)：近十日ddx 为正的天数
  - `red_continue` (number)：近期ddx 连续为正的天数

### 全量逐笔成交明细 — `subscribe_ch_l2_transaction_all`
分类：Level2数据

  - `id` (string)：成交编号
  - `time` (string)：时间
  - `price` (number)：成交价
  - `vol` (number)：成交量
  - `side` (string)：成交方向。B 主动买，S 主动卖，M 中性
  - `buy_order_id` (number)：买方委托号
  - `sell_order_id` (number)：卖方委托号

### 全量十档行情 — `subscribe_ch_l2_depth_all`
分类：Level2数据

  - `code` (string)：个股代码
  - `name` (string)：个股名称
  - `time` (string)：时间
  - `date` (string)：日期
  - `prev_close` (number)：昨收价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `price` (number)：当前价
  - `volume` (number)：成交量。单位：股
  - `amount` (number)：成交额。单位元
  - `bids` (array<object>)：买十档信息{'level': 档位, 'price': 价格, 'volume': 挂单量}
      - `level` (integer)：档位（1~10）
      - `price` (number)：价格
      - `volume` (number)：挂单量
  - `asks` (array<object>)：卖十档信息{'level': 档位, 'price': 价格, 'volume': 挂单量}
      - `level` (integer)：档位（1~10）
      - `price` (number)：价格
      - `volume` (number)：挂单量

### 个股千档数据 — `get_ch_stock_thousand_level_order`
分类：Level2数据

  - `buy` (object)：买方数据
      - `total_vol` (number)：买方挂单总量（手）
      - `total_amt` (number)：买方挂单总金额（元）
      - `avg_price` (number)：买方挂单均价
      - `levels` (array<object>)：买方各档位明细
          - `level` (integer)：档位序号
          - `type` (string)：档位名称（买1/买2…）
          - `price` (number)：该档报价
          - `volume` (integer)：该档委托量（手）
          - `orders` (integer)：该档挂单笔数
          - `details` (array<number>)：该档每笔挂单量明细（手）
  - `sell` (object)：卖方数据
      - `total_vol` (number)：挂单总量
      - `total_amt` (number)：挂单总金额
      - `avg_price` (number)：挂单均价
      - `levels` (array<object>)：挂单明细
          - `level` (integer)：档位序号
          - `type` (string)：档位名称（卖1/卖2…）
          - `price` (number)：该档报价
          - `volume` (integer)：该档委托量（手）
          - `orders` (integer)：该档挂单笔数
          - `details` (array<number>)：该档每笔挂单量明细（手）

### 订阅个股千档行情 — `subscribe_ch_stock_thousand_level`
分类：Level2数据

  - `code` (string)：个股代码
  - `depth` (object)：服务端报告的总档位深度
      - `B` (integer)：买方总档位深度
      - `S` (integer)：卖方总档位深度
  - `bids` (array<object>)：买方各档位明细
      - `level` (integer)：买档序号
      - `price` (number)：该档价格
      - `volume` (integer)：该档挂单量
  - `asks` (array<object>)：卖方各档位明细
      - `level` (integer)：卖档序号
      - `price` (number)：该档价格
      - `volume` (integer)：该档挂单量

### 个股实时大单成交明细 — `get_ch_stock_big_order`
分类：Level2数据

  - `ticktime` (string)：时间
  - `price` (number)：成交价
  - `volume` (number)：成交量。单位：股
  - `amount` (number)：成交额。单位：元
  - `kind` (string)：成交类型。U 主动买入，D 主动卖出，E 中性

### 个股l2分价成交明细 — `get_ch_stock_price_summarize`
分类：Level2数据

  - `price` (string)：成交价格
  - `vol` (string)：成交量(股)
  - `zb` (number)：该价位成交量占总成交量比例
  - `jml` (number)：主动买入占比
  - `b_vol` (string)：主动买量(股)
  - `s_vol` (string)：主动卖量(股)

### 个股l2分价成交明细历史 — `get_ch_stock_price_summarize_history`
分类：Level2数据

  - `date` (string)：日期
  - `val` (array<number>)：分家数据列表

### 个股实时资金流数据 — `get_ch_stock_l2_fund_flow_sa`
分类：Level2数据

  - `time` (string)：时间
  - `super_big_net_amt` (number)：超大单净额。单位：元
  - `big_net_amt` (number)：大单净额。单位：元
  - `medium_net_amt` (number)：中单净额。单位：元
  - `small_net_amt` (number)：小单净额。单位：元
  - `price` (number)：当前价
  - `change_pct` (number)：涨跌幅

### 个股实时资金流通道 — `subscribe_ch_l2_stock_money_flow_all`
分类：Level2数据

  - `symbol` (string)：带交易所前缀代码
  - `code` (string)：6位股票代码
  - `time` (string)：数据快照时间
  - `prev_close` (number)：昨收价（元）
  - `price` (number)：现价/最新价（元）
  - `open` (number)：今开价（元）
  - `high` (number)：当日最高价（元）
  - `low` (number)：当日最低价（元）
  - `volume` (number)：成交量（股）
  - `amount` (number)：成交额（元）
  - `sb_buy` (number)：超大单流入金额（元）
  - `sb_sell` (number)：超大单流出金额（元）
  - `b_buy` (number)：大单流入金额（元）
  - `b_sell` (number)：大单流出金额（元）
  - `m_buy` (number)：中单流入金额（元）
  - `m_sell` (number)：中单流出金额（元）
  - `s_buy` (number)：小单流入金额（元）
  - `s_sell` (number)：小单流出金额（元）
  - `ddjl_1d` (number)：当日大单净量（%）
  - `ddjl_3d` (number)：近3日累计大单净量（%）
  - `ddjl_5d` (number)：近5日累计大单净量（%）
  - `ddjl_10d` (number)：近10日累计大单净量（%）
  - `ddjl_20d` (number)：近20日累计大单净量（%）
  - `mf_1d` (number)：当日主力净流入（元）
  - `mf_3d` (number)：近3日累计主力净流入（元）
  - `mf_5d` (number)：近5日累计主力净流入（元）
  - `mf_10d` (number)：近10日累计主力净流入（元）
  - `mf_20d` (number)：近20日累计主力净流入（元）

### 获取所有个股实时资金流列表 — `get_ch_all_stock_fund_flow`
分类：Level2数据

  - `symbol` (string)：带交易所前缀代码
  - `code` (string)：6位股票代码
  - `time` (string)：数据快照时间
  - `prev_close` (number)：昨收价（元）
  - `price` (number)：现价/最新价（元）
  - `open` (number)：今开价（元）
  - `high` (number)：当日最高价（元）
  - `low` (number)：当日最低价（元）
  - `volume` (number)：成交量（股）
  - `amount` (number)：成交额（元）
  - `sb_buy` (number)：超大单流入金额（元）
  - `sb_sell` (number)：超大单流出金额（元）
  - `b_buy` (number)：大单流入金额（元）
  - `b_sell` (number)：大单流出金额（元）
  - `m_buy` (number)：中单流入金额（元）
  - `m_sell` (number)：中单流出金额（元）
  - `s_buy` (number)：小单流入金额（元）
  - `s_sell` (number)：小单流出金额（元）
  - `ddjl_1d` (number)：当日大单净量（%）
  - `ddjl_3d` (number)：近3日累计大单净量（%）
  - `ddjl_5d` (number)：近5日累计大单净量（%）
  - `ddjl_10d` (number)：近10日累计大单净量（%）
  - `ddjl_20d` (number)：近20日累计大单净量（%）
  - `mf_1d` (number)：当日主力净流入（元）
  - `mf_3d` (number)：近3日累计主力净流入（元）
  - `mf_5d` (number)：近5日累计主力净流入（元）
  - `mf_10d` (number)：近10日累计主力净流入（元）
  - `mf_20d` (number)：近20日累计主力净流入（元）

### 市场实时资金流数据 — `get_ch_all_market_l2_fund_flow`
分类：Level2数据

  - `minline` (array<object>)：当日分时累计净流入序列，每分钟一条（09:30~15:00）
      - `time` (string)：时间 HH:MM:SS
      - `date` (string)：日期 YYYY-MM-DD
      - `super_big_net_amt` (number)：超大单累计净流入（元）
      - `big_net_amt` (number)：大单累计净流入（元）
      - `medium_net_amt` (number)：中单累计净流入（元）
      - `small_net_amt` (number)：小单累计净流入（元）
  - `close_detail` (object)：买卖额明细
      - `super_big_in` (number)：超大单累计买入额（元）
      - `super_big_out` (number)：超大单累计卖出额（元）
      - `big_in` (number)：大单累计买入额（元）
      - `big_out` (number)：大单累计卖出额（元）
      - `medium_in` (number)：中单累计买入额（元）
      - `medium_out` (number)：中单累计卖出额（元）
      - `small_in` (number)：小单累计买入额（元）
      - `small_out` (number)：小单累计卖出额（元）

### 上证指数实时资金流数据 — `get_ch_sh_market_l2_fund_flow`
分类：Level2数据

  - `time` (string)：时间
  - `date` (string)：日期
  - `super_big_net_amt` (number)：超大单净流入金额。单位：元
  - `big_net_amt` (number)：大单净流入金额。单位：元
  - `medium_net_amt` (number)：中单净流入金额。单位：元
  - `small_net_amt` (number)：小单净流入金额。单位：元
  - `super_big_in` (number)：超大单买入金额。单位：元
  - `super_big_out` (number)：超大单卖出金额。单位：元
  - `big_in` (number)：大单买入金额。单位：元
  - `big_out` (number)：大单卖出金额。单位：元
  - `medium_in` (number)：中单买入金额。单位：元
  - `medium_out` (number)：中单卖出金额。单位：元
  - `small_in` (number)：小单买入金额。单位：元
  - `small_out` (number)：小单卖出金额。单位：元

### 深圳市场实时资金流数据 — `get_ch_sz_market_l2_fund_flow`
分类：Level2数据

  - `time` (string)：时间
  - `date` (string)：日期
  - `super_big_net_amt` (number)：超大单净流入金额。单位：元
  - `big_net_amt` (number)：大单净流入金额。单位：元
  - `medium_net_amt` (number)：中单净流入金额。单位：元
  - `small_net_amt` (number)：小单净流入金额。单位：元
  - `super_big_in` (number)：超大单买入金额。单位：元
  - `super_big_out` (number)：超大单卖出金额。单位：元
  - `big_in` (number)：大单买入金额。单位：元
  - `big_out` (number)：大单卖出金额。单位：元
  - `medium_in` (number)：中单买入金额。单位：元
  - `medium_out` (number)：中单卖出金额。单位：元
  - `small_in` (number)：小单买入金额。单位：元
  - `small_out` (number)：小单卖出金额。单位：元

### 创业板实时资金流数据 — `get_ch_cyb_market_l2_fund_flow`
分类：Level2数据

  - `time` (string)：时间
  - `date` (string)：日期
  - `super_big_net_amt` (number)：超大单净流入金额。单位：元
  - `big_net_amt` (number)：大单净流入金额。单位：元
  - `medium_net_amt` (number)：中单净流入金额。单位：元
  - `small_net_amt` (number)：小单净流入金额。单位：元
  - `super_big_in` (number)：超大单买入金额。单位：元
  - `super_big_out` (number)：超大单卖出金额。单位：元
  - `big_in` (number)：大单买入金额。单位：元
  - `big_out` (number)：大单卖出金额。单位：元
  - `medium_in` (number)：中单买入金额。单位：元
  - `medium_out` (number)：中单卖出金额。单位：元
  - `small_in` (number)：小单买入金额。单位：元
  - `small_out` (number)：小单卖出金额。单位：元

### 科创板实时资金流数据 — `get_ch_kcb_market_l2_fund_flow`
分类：Level2数据

  - `time` (string)：时间
  - `date` (string)：日期
  - `super_big_net_amt` (number)：超大单净流入金额。单位：元
  - `big_net_amt` (number)：大单净流入金额。单位：元
  - `medium_net_amt` (number)：中单净流入金额。单位：元
  - `small_net_amt` (number)：小单净流入金额。单位：元
  - `super_big_in` (number)：超大单买入金额。单位：元
  - `super_big_out` (number)：超大单卖出金额。单位：元
  - `big_in` (number)：大单买入金额。单位：元
  - `big_out` (number)：大单卖出金额。单位：元
  - `medium_in` (number)：中单买入金额。单位：元
  - `medium_out` (number)：中单卖出金额。单位：元
  - `small_in` (number)：小单买入金额。单位：元
  - `small_out` (number)：小单卖出金额。单位：元

### 逐笔还原通道 — `subscribe_ch_stock_l2_trans`
分类：Level2数据

  - `code` (string)：6 位个股代码
  - `id` (number)：成交序号
  - `time` (string)：成交时间 HH:MM:SS
  - `price` (number)：成交价（元）
  - `vol` (number)：成交量（股）
  - `side` (number)：0=主动买 1=主动卖
  - `buy_order_no` (number)：买方委托号
  - `sell_order_no` (number)：卖方委托号
  - `buy_price` (number)：买方委托价
  - `sell_price` (number)：卖方委托价
  - `buy_vol` (number)：买方委托量（股）
  - `sell_vol` (number)：卖方委托量（股）

### 逐笔还原回放通道 — `subscribe_ch_stock_l2_replay_trans`
分类：Level2数据

  - `code` (string)：6 位代码
  - `n` (integer)：本批记录数
  - `data` (array<object>)：成交记录数组
      - `code` (string)：6 位代码
      - `id` (integer)：成交序号
      - `time` (string)：成交时间 HH:MM:SS
      - `price` (number)：成交价（元）
      - `vol` (integer)：成交量（股）
      - `side` (integer)：0=主动买，1=主动卖
      - `buy_order_no` (integer)：买方委托号
      - `sell_order_no` (integer)：卖方委托号
      - `buy_price` (number)：买方委托价（元）
      - `sell_price` (number)：卖方委托价（元）
      - `buy_vol` (integer)：买方委托量（股）
      - `sell_vol` (integer)：卖方委托量（股）

### 逐笔委托通道 — `subscribe_ch_stock_l2_order_ex`
分类：Level2数据

  - `code` (string)：6 位个股代码
  - `id` (number)：委托序号
  - `tag` (number)：1=卖委托 2=买委托 3=卖撤 4=买撤
  - `time` (string)：委托时间 HH:MM:SS.mmm
  - `price` (number)：委托价（元）
  - `vol` (number)：委托量（股）

### 逐笔委托回放通道 — `subscribe_ch_stock_l2_replay_order`
分类：Level2数据

  - `code` (string)：6 位代码
  - `n` (integer)：本批记录数
  - `data` (array<object>)：委托记录数组
      - `code` (string)：6 位代码
      - `id` (integer)：委托序号
      - `tag` (integer)：1=卖委托 2=买委托 3=卖撤 4=买撤
      - `time` (string)：委托时间 HH:MM:SS.mmm
      - `price` (number)：委托价（元）
      - `vol` (integer)：委托量（股）

### 竞价匹配通道 — `subscribe_ch_stock_l2_auction`
分类：Level2数据

  - `code` (string)：代码
  - `time` (string)：快照时间
  - `match_price` (number)：匹配价
  - `match_vol` (number)：匹配量（股）
  - `avg_buy_price` (number)：匹配均买价
  - `avg_sell_price` (number)：匹配均卖价
  - `unmatched` (number)：未匹配量（股）
  - `buy_minus_match` (number)：均买价 − 匹配价
  - `sell_minus_match` (number)：均卖价 − 匹配价
  - `buy_offset_pct` (number)：均买价/匹配价−1（%）
  - `sell_offset_pct` (number)：均卖价/匹配价−1（%）
  - `auction_pct` (number)：匹配价/昨收−1（%）
  - `avg_buy_pct` (number)：均买价/昨收−1（%）
  - `avg_sell_pct` (number)：均卖价/昨收−1（%）
  - `sell_levels` (array)：卖侧档位
  - `buy_levels` (array)：买侧档位
  - `chart` (array)：折线

### 竞价匹配回放通道 — `subscribe_ch_stock_l2_replay_auction`
分类：Level2数据

  - `code` (string)：6 位代码
  - `n` (integer)：本批条数
  - `data` (array<object>)：竞价数据数组
      - `code` (string)：6 位代码
      - `time` (string)：竞价结束快照时间 HH:MM:SS.mmm
      - `match_price` (number)：最终匹配价（元）
      - `match_vol` (integer)：最终匹配量（股）
      - `avg_buy_price` (number)：匹配均买价（元）
      - `avg_sell_price` (number)：匹配均卖价（元）
      - `unmatched` (integer)：未匹配量（股）
      - `buy_minus_match` (number)：均买价相对匹配价的差额（元）
      - `sell_minus_match` (number)：均卖价相对匹配价的差额（元）
      - `buy_offset_pct` (number)：均买价相对匹配价的偏离幅度（%）
      - `sell_offset_pct` (number)：均卖价相对匹配价的偏离幅度（%）
      - `auction_pct` (number)：匹配价相对昨收的涨跌幅度（%）
      - `avg_buy_pct` (number)：均买价相对昨收的涨跌幅度（%）
      - `avg_sell_pct` (number)：均卖价相对昨收的涨跌幅度（%）
      - `sell_levels` (array<array>)：卖侧委托档位
          - `[0]` (integer)：档位
          - `[1]` (number)：该档委托价（元）
          - `[2]` (integer)：该档委托量（股）
          - `[3]` (integer)：该档委托笔数
      - `buy_levels` (array<array>)：买侧委托档位
          - `[0]` (integer)：档位
          - `[1]` (number)：该档委托价（元）
          - `[2]` (integer)：该档委托量（股）
          - `[3]` (integer)：该档委托笔数
      - `chart` (array<array>)：竞价折线数据
          - `[0]` (integer)：时间秒
          - `[1]` (integer)：价格×100（元）
          - `[2]` (integer)：事件标志：1=匹配事件，0=普通委托事件
          - `[3]` (integer)：量（股）

### 订阅个股逐笔还原（按代码） — `ch_sub_trans_ex`
分类：Level2数据

  - `result` (array)：订阅注册结果，成功返回空列表

### 订阅个股逐笔委托（按代码） — `ch_sub_order_ex`
分类：Level2数据

  - `result` (array)：订阅注册结果，成功返回空列表

### 订阅个股竞价匹配（按代码） — `ch_sub_auction_ex`
分类：Level2数据

  - `result` (array)：订阅注册结果，成功返回空列表

### 订阅个股千档（按代码） — `ch_stock_sub_thousand_level`
分类：Level2数据

  - `result` (array)：订阅注册结果，成功返回空列表

### 回放个股逐笔还原（按代码） — `replay_ch_stock_tran`
分类：Level2数据

  - `result` (array)：订阅注册结果，成功返回空列表

### 回放个股逐笔委托（按代码） — `replay_ch_stock_order`
分类：Level2数据

  - `result` (array)：订阅注册结果，成功返回空列表

### 回放个股竞价匹配（按代码） — `replay_ch_stock_auction`
分类：Level2数据

  - `result` (array)：订阅注册结果，成功返回空列表

### 个股资金流(数据源D) — `get_ch_stock_fund_flow_source_d`
分类：Level2数据

  - `price` (number)：最新价（元）
  - `prev_close` (number)：昨收价（元）
  - `amount` (integer)：累计成交额（元）
  - `auction` (integer)：集合竞价成交额（元）
  - `small_buy` (integer)：小单累计买入金额（元）
  - `small_sell` (integer)：小单累计卖出金额（元）
  - `mid_buy` (integer)：中单累计买入金额（元）
  - `mid_sell` (integer)：中单累计卖出金额（元）
  - `big_buy` (integer)：大单累计买入金额（元）
  - `big_sell` (integer)：大单累计卖出金额（元）
  - `xl_buy` (integer)：超大单累计买入金额（元）
  - `xl_sell` (integer)：超大单累计卖出金额（元）

### 个股DDE(数据源D) — `get_ch_stock_dde_source_d`
分类：Level2数据

  - `price` (number)：最新价（元）
  - `prev_close` (number)：昨收价（元）
  - `ddx` (number)：当日DDX（大单动向）
  - `ddy` (number)：当日DDY（涨跌动因）
  - `ddz` (number)：当日DDZ（大单差分）
  - `ddx_5d` (number)：5日DDX
  - `ddy_5d` (number)：5日DDY
  - `ddx_10d` (number)：10日DDX
  - `ddy_10d` (number)：10日DDY
  - `ddx_positive_continue_days` (integer)：DDX连续为正天数（天）
  - `ddx_positive_in_five` (integer)：5日内DDX为正天数（天）
  - `ddx_positive_in_ten` (integer)：10日内DDX为正天数（天）
  - `bbd_amount` (number)：大单净额（万元）
  - `big_odd_buy_ratio` (number)：大单买入占总成交额比例（%）
  - `big_odd_sell_ratio` (number)：大单卖出占总成交额比例（%）
  - `big_odd_ratio` (number)：大单单差（%）
  - `medium_odd_ratio` (number)：中单单差（%）
  - `small_odd_ratio` (number)：小单单差（%）
  - `small_odd_buy_ratio` (number)：小单买入占总成交额比例（%）
  - `small_odd_sell_ratio` (number)：小单卖出占总成交额比例（%）
  - `xl_odd_ratio` (number)：超大单单差（%）
  - `xl_odd_buy_ratio` (number)：超大单买入占总成交额比例（%）
  - `xl_odd_sell_ratio` (number)：超大单卖出占总成交额比例（%）

### 订阅单只个股L2资金流 — `subscribe_ch_l2_stock_money_flow_single`
分类：Level2数据

  - `symbol` (string)：带交易所前缀代码
  - `code` (string)：6位股票代码
  - `time` (string)：数据快照时间
  - `prev_close` (number)：昨收价（元）
  - `price` (number)：现价/最新价（元）
  - `open` (number)：今开价（元）
  - `high` (number)：当日最高价（元）
  - `low` (number)：当日最低价（元）
  - `volume` (number)：成交量（股）
  - `amount` (number)：成交额（元）
  - `sb_buy` (number)：超大单流入金额（元）
  - `sb_sell` (number)：超大单流出金额（元）
  - `b_buy` (number)：大单流入金额（元）
  - `b_sell` (number)：大单流出金额（元）
  - `m_buy` (number)：中单流入金额（元）
  - `m_sell` (number)：中单流出金额（元）
  - `s_buy` (number)：小单流入金额（元）
  - `s_sell` (number)：小单流出金额（元）
  - `ddjl_1d` (number)：当日大单净量（%）
  - `ddjl_3d` (number)：近3日累计大单净量（%）
  - `ddjl_5d` (number)：近5日累计大单净量（%）
  - `ddjl_10d` (number)：近10日累计大单净量（%）
  - `ddjl_20d` (number)：近20日累计大单净量（%）
  - `mf_1d` (number)：当日主力净流入（元）
  - `mf_3d` (number)：近3日累计主力净流入（元）
  - `mf_5d` (number)：近5日累计主力净流入（元）
  - `mf_10d` (number)：近10日累计主力净流入（元）
  - `mf_20d` (number)：近20日累计主力净流入（元）

### 批量订阅个股L2资金流 — `subscribe_ch_l2_stock_money_flow_batch`
分类：Level2数据

  - `symbol` (string)：带交易所前缀代码
  - `code` (string)：6位股票代码
  - `time` (string)：数据快照时间
  - `prev_close` (number)：昨收价（元）
  - `price` (number)：现价/最新价（元）
  - `open` (number)：今开价（元）
  - `high` (number)：当日最高价（元）
  - `low` (number)：当日最低价（元）
  - `volume` (number)：成交量（股）
  - `amount` (number)：成交额（元）
  - `sb_buy` (number)：超大单流入金额（元）
  - `sb_sell` (number)：超大单流出金额（元）
  - `b_buy` (number)：大单流入金额（元）
  - `b_sell` (number)：大单流出金额（元）
  - `m_buy` (number)：中单流入金额（元）
  - `m_sell` (number)：中单流出金额（元）
  - `s_buy` (number)：小单流入金额（元）
  - `s_sell` (number)：小单流出金额（元）
  - `ddjl_1d` (number)：当日大单净量（%）
  - `ddjl_3d` (number)：近3日累计大单净量（%）
  - `ddjl_5d` (number)：近5日累计大单净量（%）
  - `ddjl_10d` (number)：近10日累计大单净量（%）
  - `ddjl_20d` (number)：近20日累计大单净量（%）
  - `mf_1d` (number)：当日主力净流入（元）
  - `mf_3d` (number)：近3日累计主力净流入（元）
  - `mf_5d` (number)：近5日累计主力净流入（元）
  - `mf_10d` (number)：近10日累计主力净流入（元）
  - `mf_20d` (number)：近20日累计主力净流入（元）

### 利润表 — `get_ch_stock_income_statement`
分类：财务数据

  - `net_profit_adjusted` (number)：扣除非经常性损益后的净利润
  - `tag_time` (string)：报告期
  - `net_profit_minority` (number)：少数股东损益
  - `basic_eps` (number)：基本每股收益
  - `me` (number)：综合收益总额
  - `adjusted_eps` (number)：扣除非经常性损益每股收益
  - `operating_revenue` (number)：营业收入
  - `comprehensive_income` (number)：归属于母公司综合收益
  - `operating_costs` (number)：营业成本
  - `announce_time` (string)：营业税金及附加
  - `sales_expenses` (number)：sales_expenses
  - `management_expenses` (number)：管理费用
  - `financial_expenses` (number)：财务费用
  - `rd_expenses` (number)：研发费用
  - `other_gains` (number)：其他收益
  - `investment_income` (number)：投资收益
  - `fair_value_gain_loss` (number)：公允价值变动损益
  - `asset_impairment_loss` (number)：资产减值损失
  - `credit_impairment_loss` (number)：信用减值损失
  - `asset_disposal_gain_loss` (number)：资产处置收益
  - `operating_profit` (number)：营业利润
  - `non_operating_income` (number)：营业外收入
  - `total_profit` (number)：利润总额
  - `income_tax_expense` (number)：所得税费用
  - `net_profit` (number)：净利润
  - `net_profit_attributable_parent` (number)：归属于母公司所有者的净利润
  - `other_comprehensive_income` (number)：其他综合收益
  - `total_comprehensive_income` (number)：综合收益总额
  - `comprehensive_income_parent` (number)：归属于母公司综合收益
  - `comprehensive_income_minority` (number)：归属于少数股东综合收益
  - `diluted_eps` (number)：稀释每股收益
  - `operating_revenue_ttm` (number)：营业总收入TTM
  - `operating_revenue_single_quarter` (number)：营业总收入(单季度)
  - `net_profit_single_quarter` (number)：净利润（单季度）
  - `operating_costs_single_quarter` (number)：营业成本（单季度）
  - `interest_income` (number)：利息收入
  - `premium_earned` (number)：已赚保费
  - `commission_income` (number)：手续费及佣金收入
  - `interest_expense` (number)：利息支出
  - `commission_expense` (number)：手续费及佣金支出
  - `surrender_value` (number)：退保金
  - `net_claims_expense` (number)：赔付支出净额
  - `net_insurance_contract_reserve` (number)：提取保险合同准备金净额
  - `policy_dividend_expense` (number)：保单红利支出
  - `reinsurance_expense` (number)：分保费用
  - `exchange_gain_loss` (number)：汇兑收益
  - `net_fair_value_hedge_gain` (number)：净敞口套期收益
  - `other_business_income` (number)：其他业务收入
  - `business_management_expenses` (number)：业务及管理费
  - `other_business_costs` (number)：其他业务成本
  - `operating_expenses` (number)：
  - `non_operating_expenses` (number)：

### 现金流表 — `get_ch_stock_cash_flow_statement`
分类：财务数据

  - `announce_time` (string)：公告日期
  - `tag_time` (string)：报告期
  - `cash_from_sales` (number)：销售商品、提供劳务收到的现金
  - `tax_refunds_received` (number)：收到的税费返还
  - `other_operating_cash_in` (number)：收到其他与经营活动有关的现金
  - `total_operating_cash_in` (number)：经营活动现金流入小计
  - `cash_for_goods` (number)：购买商品、接受劳务支付的现金
  - `cash_to_employees` (number)：支付给职工以及为职工支付的现金
  - `tax_payments` (number)：支付的各项税费
  - `other_operating_cash_out` (number)：支付其他与经营活动有关的现金
  - `total_operating_cash_out` (number)：经营活动现金流出小计
  - `net_operating_cash_flow` (number)：经营活动产生的现金流量净额
  - `net_operating_cash_flow2` (number)：经营活动产生的现金流量净额2
  - `cash_from_investment_recovery` (number)：收回投资收到的现金
  - `cash_from_investment_income` (number)：取得投资收益收到的现金
  - `cash_from_asset_disposal` (number)：处置固定资产、无形资产和其他长期资产收回的现金净额
  - `cash_from_subsidiary_disposal` (number)：处置子公司及其他营业单位收到的现金净额
  - `other_investing_cash_in` (number)：收到其他与投资活动有关的现金
  - `total_investing_cash_in` (number)：投资活动现金流入小计
  - `cash_for_asset_purchase` (number)：购建固定资产、无形资产和其他长期资产支付的现金
  - `cash_for_investment` (number)：投资支付的现金
  - `cash_for_subsidiary_acquisition` (number)：取得子公司及其他营业单位支付的现金净额
  - `other_investing_cash_out` (number)：支付其他与投资活动有关的现金
  - `total_investing_cash_out` (number)：投资活动现金流出小计
  - `net_investing_cash_flow` (number)：投资活动产生的现金流量净额
  - `cash_from_capital_absorption` (number)：吸收投资收到的现金
  - `cash_from_borrowing` (number)：取得借款收到的现金
  - `other_financing_cash_in` (number)：收到其他与筹资活动有关的现金
  - `total_financing_cash_in` (number)：筹资活动现金流入小计
  - `cash_for_debt_repayment` (number)：偿还债务支付的现金
  - `cash_for_dividends` (number)：分配股利、利润或偿付利息支付的现金
  - `other_financing_cash_out` (number)：支付其他与筹资活动有关的现金
  - `total_financing_cash_out` (number)：筹资活动现金流出小计
  - `net_financing_cash_flow` (number)：筹资活动产生的现金流量净额
  - `exchange_rate_effect` (number)：汇率变动对现金的影响
  - `other_cash_effects` (number)：其他原因对现金的影响
  - `net_cash_increase` (number)：现金及现金等价物净增加额
  - `beginning_cash_balance` (number)：期初现金及现金等价物余额
  - `ending_cash_balance` (number)：期末现金及现金等价物余额
  - `asset_impairment_provision` (number)：资产减值准备
  - `depreciation_amortization` (number)：固定资产折旧、油气资产折耗、生产性生物资产折旧
  - `intangible_assets_amortization` (number)：无形资产摊销
  - `long_term_prepaid_expenses_amortization` (number)：长期待摊费用摊销
  - `loss_on_asset_disposal` (number)：处置固定资产、无形资产和其他长期资产的损失
  - `loss_on_fixed_assets_retirement` (number)：固定资产报废损失
  - `fair_value_change_loss` (number)：公允价值变动损失
  - `financial_expenses_cf` (number)：财务费用
  - `investment_loss` (number)：投资损失
  - `deferred_tax_assets_decrease` (number)：递延所得税资产减少
  - `deferred_tax_liabilities_increase` (number)：递延所得税负债增加
  - `inventory_decrease` (number)：存货的减少
  - `operating_receivables_decrease` (number)：经营性应收项目的减少
  - `operating_payables_increase` (number)：经营性应付项目的增加
  - `other_adjustments` (number)：其他
  - `net_increase_customer_deposits` (number)：客户存款和同业存放款项净增加额
  - `net_increase_central_bank_borrowing` (number)：向中央银行借款净增加额
  - `net_increase_other_financial_institutions` (number)：向其他金融机构拆入资金净增加额
  - `cash_from_insurance_premiums` (number)：收到原保险合同保费取得的现金
  - `net_cash_from_reinsurance` (number)：收到再保险业务现金净额
  - `net_increase_policy_holder_deposits` (number)：保户储金及投资款净增加额
  - `net_increase_trading_assets` (number)：处置以公允价值计量且其变动计入当期损益的金融资产净增加额
  - `cash_from_interest_commission` (number)：收取利息、手续费及佣金的现金
  - `net_increase_borrowed_funds` (number)：拆入资金净增加额
  - `net_increase_repurchase` (number)：回购业务资金净增加额
  - `net_increase_customer_loans` (number)：客户贷款及垫款净增加额
  - `net_increase_deposits_central_bank` (number)：存放中央银行和同业款项净增加额
  - `cash_for_insurance_claims` (number)：支付原保险合同赔付款项的现金
  - `cash_for_interest_commission` (number)：支付利息、手续费及佣金的现金
  - `cash_for_policy_dividends` (number)：支付保单红利的现金
  - `investment_property_depreciation` (number)：投资性房地产的折旧及摊销
  - `right_of_use_assets_depreciation` (number)：使用权资产折旧
  - `net_increase_interest_fees` (number)：收取利息和手续费净增加额(金融类)
  - `cash_for_fees` (number)：支付手续费的现金(金融类)
  - `cash_for_bond_issuance` (number)：发行债券支付的现金(金融类)

### 财务主表 — `get_ch_stock_financial_indicators`
分类：财务数据

  - `announce_time` (string)：公告日期
  - `tag_time` (string)：报告期
  - `eps` (number)：基本每股收益
  - `adjusted_eps` (number)：扣除非经常性损益每股收益
  - `undistributed_profit_per_share` (number)：每股未分配利润
  - `net_assets_per_share` (number)：每股净资产
  - `capital_reserve_per_share` (number)：每股资本公积金
  - `operating_cash_flow_per_share` (number)：每股经营现金流量
  - `free_cash_flow_per_share` (number)：每股企业自由现金流
  - `shareholder_free_cash_flow_per_share` (number)：每股股东自由现金流
  - `roe` (number)：净资产收益率
  - `weighted_roe` (number)：加权净资产收益率
  - `roic` (number)：投入资本回报率(ROIC)
  - `return_on_investment` (number)：投资收益率
  - `net_profit_margin` (number)：销售净利率
  - `total_assets_profit_margin` (number)：总资产净利率
  - `profit_margin` (number)：净利润率
  - `gross_margin` (number)：销售毛利率
  - `cost_profit_margin` (number)：成本费用利润率
  - `operating_profit_margin` (number)：营业利润率
  - `tax_rate` (number)：营业税金率
  - `cost_rate` (number)：营业成本率
  - `three_expense_ratio` (number)：三费比重
  - `management_expense_ratio` (number)：管理费用率
  - `financial_expense_ratio` (number)：财务费用率
  - `ebit` (number)：息税前利润(EBIT)
  - `ebitda` (number)：息税折旧摊销前利润(EBITDA)
  - `ebitda_to_revenue` (number)：EBITDA/营业总收入
  - `accounts_receivable_turnover` (number)：应收帐款周转率
  - `inventory_turnover` (number)：存货周转率
  - `working_capital_turnover` (number)：运营资金周转率
  - `total_assets_turnover` (number)：总资产周转率
  - `fixed_assets_turnover` (number)：固定资产周转率
  - `accounts_receivable_turnover_days` (number)：应收帐款周转天数
  - `inventory_turnover_days` (number)：存货周转天数
  - `current_assets_turnover` (number)：流动资产周转率
  - `current_assets_turnover_days` (number)：流动资产周转天数
  - `total_assets_turnover_days` (number)：总资产周转天数
  - `equity_turnover` (number)：股东权益周转率
  - `current_ratio` (number)：流动比率
  - `quick_ratio` (number)：速动比率
  - `cash_ratio` (number)：现金比率
  - `interest_coverage_ratio` (number)：利息保障倍数
  - `non_current_liabilities_ratio` (number)：非流动负债比率
  - `current_liabilities_ratio` (number)：流动负债比率
  - `tangible_assets_debt_ratio` (number)：有形资产净值债务率
  - `equity_multiplier` (number)：权益乘数
  - `equity_to_liabilities` (number)：股东的权益/负债合计
  - `tangible_assets_to_liabilities` (number)：有形资产/负债合计
  - `operating_cash_flow_to_liabilities` (number)：经营活动产生的现金流量净额/负债合计
  - `ebitda_to_liabilities` (number)：EBITDA/负债合计
  - `asset_liability_ratio` (number)：资产负债率
  - `current_assets_ratio` (number)：流动资产比率
  - `cash_ratio_to_assets` (number)：货币资金比率
  - `inventory_ratio` (number)：存货比率
  - `fixed_assets_ratio` (number)：固定资产比率
  - `liability_structure_ratio` (number)：负债结构比
  - `parent_equity_to_invested_capital` (number)：归属于母公司股东权益/全部投入资本
  - `equity_to_interest_bearing_debt` (number)：股东的权益/带息债务
  - `tangible_assets_to_net_debt` (number)：有形资产/净债务
  - `interest_bearing_debt_ratio` (number)：有息负债率
  - `revenue_growth` (number)：营业收入增长率
  - `net_profit_growth` (number)：净利润增长率
  - `net_assets_growth` (number)：净资产增长率
  - `fixed_assets_growth` (number)：固定资产增长率
  - `total_assets_growth` (number)：总资产增长率
  - `investment_income_growth` (number)：投资收益增长率
  - `operating_profit_growth` (number)：营业利润增长率
  - `adjusted_eps_growth` (number)：扣非每股收益同比
  - `adjusted_net_profit_growth` (number)：扣非净利润同比
  - `operating_cash_flow_to_revenue` (number)：经营活动产生的现金流量净额/营业收入
  - `sales_cash_to_revenue` (number)：销售商品提供劳务收到的现金/营业收入
  - `revenue_cash_content` (number)：营业收入现金含量
  - `operating_cash_flow_to_profit` (number)：经营活动产生的现金流量净额/经营活动净收益
  - `capital_expenditure_to_depreciation` (number)：资本支出/折旧和摊销
  - `net_cash_flow_per_share` (number)：每股现金流量净额
  - `operating_cash_flow_to_short_term_debt` (number)：经营净现金比率（短期债务）
  - `operating_cash_flow_to_total_debt` (number)：经营净现金比率（全部债务）
  - `operating_cash_flow_to_net_profit` (number)：经营活动现金净流量与净利润比率
  - `total_assets_cash_recovery` (number)：全部资产现金回收率
  - `audit_opinion` (integer)：审计意见 0-未审计,1-无保留意见,2-带强调事项段的无保留意见,3-保留意见,4-无法表示意见,5-否定意见及其他
  - `dividend_payout_ratio` (number)：股利支付率
  - `financial_total_score` (number)：财务总评分

### 资产负债表 — `get_ch_stock_balance_sheet`
分类：财务数据

  - `announce_time` (string)：公告日期
  - `tag_time` (string)：报告期
  - `cash` (number)：货币资金
  - `trading_financial_assets` (number)：交易性金融资产
  - `notes_receivable` (number)：应收票据
  - `accounts_receivable` (number)：应收账款
  - `prepayments` (number)：预付款项
  - `other_receivables` (number)：其他应收款
  - `intercompany_receivables` (number)：应收关联公司款
  - `interest_receivable` (number)：应收利息
  - `dividends_receivable` (number)：应收股利
  - `inventory` (number)：存货
  - `consumable_biological_assets` (number)：消耗性生物资产
  - `non_current_assets_due_within_one_year` (number)：一年内到期的非流动资产
  - `other_current_assets` (number)：其他流动资产
  - `total_current_assets` (number)：流动资产合计
  - `available_for_sale_financial_assets` (number)：可供出售金融资产
  - `held_to_maturity_investments` (number)：持有至到期投资
  - `long_term_receivables` (number)：长期应收款
  - `long_term_equity_investment` (number)：长期股权投资
  - `investment_property` (number)：投资性房地产
  - `fixed_assets` (number)：固定资产
  - `construction_in_progress` (number)：在建工程
  - `construction_materials` (number)：工程物资
  - `fixed_assets_for_disposal` (number)：固定资产清理
  - `productive_biological_assets` (number)：生产性生物资产
  - `oil_gas_assets` (number)：油气资产
  - `intangible_assets` (number)：无形资产
  - `development_expenditure` (number)：开发支出
  - `goodwill` (number)：商誉
  - `long_term_prepaid_expenses` (number)：长期待摊费用
  - `deferred_tax_assets` (number)：递延所得税资产
  - `other_non_current_assets` (number)：其他非流动资产
  - `total_non_current_assets` (number)：非流动资产合计
  - `total_assets` (number)：资产总计
  - `short_term_loans` (number)：短期借款
  - `trading_financial_liabilities` (number)：交易性金融负债
  - `notes_payable` (number)：应付票据
  - `accounts_payable` (number)：应付账款
  - `advance_receipts` (number)：预收款项
  - `employee_compensation_payable` (number)：应付职工薪酬
  - `taxes_payable` (number)：应交税费
  - `interest_payable` (number)：应付利息
  - `dividends_payable` (number)：应付股利
  - `other_payables` (number)：其他应付款
  - `intercompany_payables` (number)：应付关联公司款
  - `non_current_liabilities_due_within_one_year` (number)：一年内到期的非流动负债
  - `other_current_liabilities` (number)：其他流动负债
  - `total_current_liabilities` (number)：流动负债合计
  - `long_term_loans` (number)：长期借款
  - `bonds_payable` (number)：应付债券
  - `long_term_payables` (number)：长期应付款
  - `special_payables` (number)：专项应付款
  - `provisions` (number)：预计负债(非流动负债)
  - `deferred_tax_liabilities` (number)：递延所得税负债
  - `other_non_current_liabilities` (number)：其他非流动负债
  - `total_non_current_liabilities` (number)：非流动负债合计
  - `total_liabilities` (number)：负债合计
  - `share_capital` (number)：实收资本（或股本）
  - `capital_reserve` (number)：资本公积
  - `surplus_reserve` (number)：盈余公积
  - `treasury_shares` (number)：减：库存股
  - `undistributed_profit` (number)：未分配利润
  - `minority_interest` (number)：少数股东权益
  - `foreign_currency_translation_difference` (number)：外币报表折算价差
  - `abnormal_operation_adjustment` (number)：非正常经营项目收益调整
  - `total_owners_equity` (number)：所有者权益（或股东权益）合计
  - `total_liabilities_and_equity` (number)：负债和所有者（或股东权益）合计
  - `notes_and_accounts_payable` (number)：应付票据及应付账款
  - `notes_and_accounts_receivable` (number)：应收票据及应收账款
  - `deferred_income_non_current` (number)：递延收益(资产负债表-非流动负债)
  - `other_comprehensive_income_bs` (number)：其他综合收益(资产负债表)
  - `other_equity_instruments` (number)：其他权益工具(资产负债表)
  - `special_reserve` (number)：专项储备
  - `right_of_use_assets` (number)：使用权资产
  - `lease_liabilities` (number)：租赁负债
  - `contract_liabilities` (number)：合同负债
  - `contract_assets` (number)：合同资产
  - `other_assets` (number)：其他资产
  - `financing_receivables` (number)：应收款项融资

### 财务辅助表 — `get_ch_stock_auxiliary_data`
分类：财务数据

  - `announce_time` (string)：公告日期
  - `tag_time` (string)：报告期
  - `net_profit_last_year` (number)：近一年净利润(元)
  - `revenue_last_year` (number)：最近一年营业收入(万元)
  - `net_profit_parent_last_year` (number)：近一年归母净利润(万元)
  - `adjusted_net_profit_last_year` (number)：近一年扣非净利润(万元)
  - `operating_profit_last_year` (number)：近一年营业利润(万元)
  - `operating_cash_flow_last_year` (number)：近一年经营活动现金流净额
  - `investing_cash_flow_last_year` (number)：近一年投资活动现金流净额(万元)
  - `net_cash_flow_last_year` (number)：近一年现金净流量(万元)
  - `revenue_ttm` (number)：营业总收入TTM(万元)
  - `operating_costs_non_financial_last_year` (number)：近一年营业成本-非金融类(万元)
  - `operating_costs_financial_last_year` (number)：近一年营业成本-金融类(万元)
  - `eps_single_quarter` (number)：基本每股收益（单季度）
  - `adjusted_eps_single_quarter` (number)：扣非每股收益(单季度)
  - `revenue_single_quarter` (number)：营业总收入(单季度)(万元)
  - `net_profit_single_quarter` (number)：净利润（单季度）(万元)
  - `operating_costs_single_quarter` (number)：营业成本（单季度）(万元)
  - `domestic_sales_revenue` (number)：主营业务收入(内销)(万元)
  - `export_sales_revenue` (number)：主营业务收入(外销)(万元)
  - `preferred_shares_liabilities` (number)：其中:优先股(非流动负债科目)
  - `perpetual_bonds_liabilities` (number)：永续债(非流动负债科目)
  - `long_term_employee_payables` (number)：长期应付职工薪酬
  - `preferred_shares_equity` (number)：其中:优先股(所有者权益科目)
  - `perpetual_bonds_equity` (number)：永续债(所有者权益科目)
  - `interest_expense_detail` (number)：其中:利息费用
  - `interest_income_detail` (number)：其中:利息收入
  - `general_risk_reserve` (number)：一般风险准备(金融类)
  - `other_causes_cash_effect` (number)：加:其他原因对现金的影响2(万元)
  - `debt_to_equity` (number)：债务转为资本
  - `convertible_bonds_due` (number)：一年内到期的可转换公司债券
  - `finance_lease_assets` (number)：融资租入固定资产
  - `continuing_operations_profit` (number)：持续经营净利润
  - `discontinued_operations_profit` (number)：终止经营净利润

### 股东表 — `get_ch_stock_share_capital_and_shareholders`
分类：财务数据

  - `announce_time` (string)：公告日期
  - `tag_time` (string)：报告期
  - `total_shares` (number)：总股本
  - `circulating_a_shares` (number)：已上市流通A股
  - `circulating_b_shares` (number)：已上市流通B股
  - `circulating_h_shares` (number)：已上市流通H股
  - `free_float_shares` (number)：自由流通股
  - `restricted_a_shares` (number)：受限流通A股
  - `shareholder_count` (integer)：股东人数(户)
  - `largest_shareholder_holding` (number)：第一大股东的持股数量
  - `top_10_circulating_shareholders` (number)：十大流通股东持股数量合计
  - `top_10_shareholders` (number)：十大股东持股数量合计
  - `largest_circulating_shareholder` (number)：第一大流通股东持股量
  - `top_10_circulating_a_shares` (number)：十大流通股东持有的流通A股合计
  - `total_institutions` (integer)：机构总量（家）
  - `total_institution_holdings` (number)：机构持股总量(股)
  - `qfii_institutions` (integer)：QFII机构数
  - `qfii_holdings` (number)：QFII持股量
  - `broker_institutions` (integer)：券商机构数
  - `broker_holdings` (number)：券商持股量
  - `insurance_institutions` (integer)：保险机构数
  - `insurance_holdings` (number)：保险持股量
  - `fund_institutions` (integer)：基金机构数
  - `fund_holdings` (number)：基金持股量
  - `social_security_institutions` (integer)：社保机构数
  - `social_security_holdings` (number)：社保持股量
  - `private_equity_institutions` (integer)：私募机构数
  - `private_equity_holdings` (number)：私募持股量
  - `finance_company_institutions` (integer)：财务公司机构数
  - `finance_company_holdings` (number)：财务公司持股量
  - `annuity_institutions` (integer)：年金机构数
  - `annuity_holdings` (number)：年金持股量
  - `bank_institutions` (integer)：银行机构数
  - `bank_holdings` (number)：银行持股量
  - `general_corporate_institutions` (integer)：一般法人机构数
  - `general_corporate_holdings` (number)：一般法人持股量
  - `trust_institutions` (integer)：信托机构数
  - `trust_holdings` (number)：信托持股量
  - `special_corporate_institutions` (integer)：特殊法人机构数
  - `special_corporate_holdings` (number)：特殊法人持股量
  - `asset_management_institutions` (integer)：资管计划机构数
  - `asset_management_holdings` (number)：资管计划持股量
  - `northbound_institutions` (integer)：北上资金数（家）
  - `northbound_holdings` (number)：北上资金持股量
  - `national_team_holdings` (number)：国家队持股数量（万股）
  - `employee_count` (integer)：员工总数(人)

### 业绩预告 — `get_ch_stock_net_profit`
分类：财务数据

  - `name` (string)：股票名称
  - `tag_date` (string)：公告日期
  - `report_type` (string)：预告类型
  - `report_name` (string)：预告名称
  - `report_msg` (string)：预告摘要
  - `net_profit` (number)：净利润预告值(万元)
  - `net_profit_inc_per` (number)：净利润增长率
  - `pre_net_profit` (number)：上年同期净利润(万元)
  - `code` (string)：个股代码

### 财务核心指标(数据源C) — `get_ch_si_stock_fin_key_indicators`
分类：财务数据

  - `report_period` (string)：报告期, YYYY-MM-DD
  - `report_name` (string)：报告名称
  - `announcement_date` (string)：公告日期, YYYY-MM-DD
  - `currency` (string)：货币
  - `report_type` (string)：报表类型
  - `data_source` (string)：数据来源
  - `is_audit` (string)：是否审计
  - `accpayrt` (number)：应付账款周转率
  - `accpaytdays` (number)：应付账款周转天数
  - `accrecgturndays` (number)：应收账款周转天数
  - `accrecgturnrt` (number)：应收账款周转率
  - `assliabrt` (number)：资产负债率
  - `biztotcost` (number)：营业成本
  - `biztotinco` (number)：营业总收入
  - `cashrt` (number)：现金比率
  - `consvatquickrt` (number)：保守速动比率
  - `crps` (number)：每股资本公积金
  - `curassturndays` (number)：流动资产周转天数
  - `curassturnrt` (number)：流动资产周转率
  - `currentrt` (number)：流动比率
  - `ebitmargin` (number)：息税前利润率
  - `ebitps` (number)：每股息税前利润
  - `em` (number)：权益乘数
  - `emconms` (number)：权益乘数(含少数股权的净资产)
  - `epsbasic` (number)：基本每股收益
  - `epsdilutednewp` (number)：摊薄每股收益_最新股数
  - `epsfulldiluted` (number)：稀释每股收益
  - `equrt` (number)：产权比率
  - `fcfeps` (number)：每股股东自由现金流量
  - `fcffps` (number)：每股企业自由现金流量
  - `goodwill` (number)：商誉
  - `incotaxtotp` (number)：所得税/利润总额
  - `invturndays` (number)：存货周转天数
  - `invturnrt` (number)：存货周转率
  - `mananetr` (number)：经营现金流量净额
  - `naps` (number)：每股净资产
  - `napsadj` (number)：调整每股净资产_期末股数
  - `napsnewp` (number)：每股净资产_最新股数
  - `ncfps` (number)：每股现金流量净额
  - `netprofit` (number)：净利润
  - `npconmstoavgta` (number)：总资产净利率_平均(含少数股东损益)
  - `npcut` (number)：扣非净利润
  - `npgrt` (number)：归属母公司净利润增长率
  - `nptoavgta` (number)：总资产净利率_平均
  - `opncfps` (number)：每股现金流
  - `opncftonp` (number)：经营活动净现金/归属母公司的净利润
  - `opncftoopti` (number)：经营性现金净流量/营业总收入
  - `opncftosi` (number)：经营活动净现金/销售收入
  - `opprort` (number)：营业利润率
  - `oprevps` (number)：每股营业收入
  - `parenetp` (number)：归母净利润
  - `prototcrt` (number)：成本费用利润率
  - `quickrt` (number)：速动比率
  - `reps` (number)：每股留存收益
  - `righaggr` (number)：股东权益合计(净资产)
  - `roa` (number)：总资产报酬率(ROA)
  - `roanopatconms` (number)：息前税后总资产报酬率_平均
  - `roeavg` (number)：净资产收益率_平均
  - `roeavgcut` (number)：净资产收益率_平均_扣除非经常损益
  - `roediluted` (number)：摊薄净资产收益率
  - `roedilutedcut` (number)：摊薄净资产收益率_扣除非经常损益
  - `roeweighted` (number)：净资产收益率(ROE)
  - `roic` (number)：投入资本回报率
  - `rota` (number)：总资本回报率
  - `scostrt` (number)：销售成本率
  - `sgpmargin` (number)：毛利率
  - `snpmarginconms` (number)：销售净利率
  - `srps` (number)：每股盈余公积金
  - `tagrt` (number)：营业总收入增长率
  - `taturndays` (number)：总资产周转天数
  - `taturnrt` (number)：总资产周转率
  - `tcexprt` (number)：成本费用率
  - `toprevps` (number)：每股营业总收入
  - `triexprt` (number)：期间费用率
  - `upps` (number)：每股未分配利润
  - `accpayrt_tongbi` (number)：accpayrt 同比
  - `accpaytdays_tongbi` (number)：accpaytdays 同比
  - `accrecgturndays_tongbi` (number)：accrecgturndays 同比
  - `accrecgturnrt_tongbi` (number)：accrecgturnrt 同比
  - `assliabrt_tongbi` (number)：assliabrt 同比
  - `biztotcost_tongbi` (number)：biztotcost 同比
  - `biztotinco_tongbi` (number)：biztotinco 同比
  - `cashrt_tongbi` (number)：cashrt 同比
  - `consvatquickrt_tongbi` (number)：consvatquickrt 同比
  - `crps_tongbi` (number)：crps 同比
  - `curassturndays_tongbi` (number)：curassturndays 同比
  - `curassturnrt_tongbi` (number)：curassturnrt 同比
  - `currentrt_tongbi` (number)：currentrt 同比
  - `ebitmargin_tongbi` (number)：ebitmargin 同比
  - `ebitps_tongbi` (number)：ebitps 同比
  - `em_tongbi` (number)：em 同比
  - `emconms_tongbi` (number)：emconms 同比
  - `epsbasic_tongbi` (number)：epsbasic 同比
  - `epsdilutednewp_tongbi` (number)：epsdilutednewp 同比
  - `epsfulldiluted_tongbi` (number)：epsfulldiluted 同比
  - `equrt_tongbi` (number)：equrt 同比
  - `fcfeps_tongbi` (number)：fcfeps 同比
  - `fcffps_tongbi` (number)：fcffps 同比
  - `goodwill_tongbi` (number)：goodwill 同比
  - `incotaxtotp_tongbi` (number)：incotaxtotp 同比
  - `invturndays_tongbi` (number)：invturndays 同比
  - `invturnrt_tongbi` (number)：invturnrt 同比
  - `mananetr_tongbi` (number)：mananetr 同比
  - `naps_tongbi` (number)：naps 同比
  - `napsadj_tongbi` (number)：napsadj 同比
  - `napsnewp_tongbi` (number)：napsnewp 同比
  - `ncfps_tongbi` (number)：ncfps 同比
  - `netprofit_tongbi` (number)：netprofit 同比
  - `npconmstoavgta_tongbi` (number)：npconmstoavgta 同比
  - `npcut_tongbi` (number)：npcut 同比
  - `npgrt_tongbi` (number)：npgrt 同比
  - `nptoavgta_tongbi` (number)：nptoavgta 同比
  - `opncfps_tongbi` (number)：opncfps 同比
  - `opncftonp_tongbi` (number)：opncftonp 同比
  - `opncftoopti_tongbi` (number)：opncftoopti 同比
  - `opncftosi_tongbi` (number)：opncftosi 同比
  - `opprort_tongbi` (number)：opprort 同比
  - `oprevps_tongbi` (number)：oprevps 同比
  - `parenetp_tongbi` (number)：parenetp 同比
  - `prototcrt_tongbi` (number)：prototcrt 同比
  - `quickrt_tongbi` (number)：quickrt 同比
  - `reps_tongbi` (number)：reps 同比
  - `righaggr_tongbi` (number)：righaggr 同比
  - `roa_tongbi` (number)：roa 同比
  - `roanopatconms_tongbi` (number)：roanopatconms 同比
  - `roeavg_tongbi` (number)：roeavg 同比
  - `roeavgcut_tongbi` (number)：roeavgcut 同比
  - `roediluted_tongbi` (number)：roediluted 同比
  - `roedilutedcut_tongbi` (number)：roedilutedcut 同比
  - `roeweighted_tongbi` (number)：roeweighted 同比
  - `roic_tongbi` (number)：roic 同比
  - `rota_tongbi` (number)：rota 同比
  - `scostrt_tongbi` (number)：scostrt 同比
  - `sgpmargin_tongbi` (number)：sgpmargin 同比
  - `snpmarginconms_tongbi` (number)：snpmarginconms 同比
  - `srps_tongbi` (number)：srps 同比
  - `tagrt_tongbi` (number)：tagrt 同比
  - `taturndays_tongbi` (number)：taturndays 同比
  - `taturnrt_tongbi` (number)：taturnrt 同比
  - `tcexprt_tongbi` (number)：tcexprt 同比
  - `toprevps_tongbi` (number)：toprevps 同比
  - `triexprt_tongbi` (number)：triexprt 同比
  - `upps_tongbi` (number)：upps 同比

### 利润表(数据源C) — `get_ch_si_stock_fin_income_statements`
分类：财务数据

  - `report_period` (string)：报告期, YYYY-MM-DD
  - `report_name` (string)：报告名称
  - `announcement_date` (string)：公告日期, YYYY-MM-DD
  - `currency` (string)：货币
  - `report_type` (string)：报表类型
  - `data_source` (string)：数据来源
  - `is_audit` (string)：是否审计
  - `amortizcostassetssapi` (number)：以摊余成本计量的金融资产终止确认产生的收益
  - `asseimpalossprofit` (number)：资产减值损失
  - `assetsdislinco` (number)：资产处置收益
  - `assoinveprof` (number)：对联营企业和合营企业的投资收益
  - `basiceps` (number)：基本每股收益
  - `bizcost` (number)：营业成本
  - `bizinco` (number)：营业收入
  - `biztax` (number)：营业税金及附加
  - `biztotcost` (number)：营业总成本
  - `biztotinco` (number)：营业总收入
  - `cinaforsfv` (number)：可供出售金融资产公允价值变动损益
  - `cinalibofrbp` (number)：重新计量设定受益计划变动额
  - `compcreditfaval` (number)：企业自身信用风险公允价值变动
  - `compincoamt` (number)：综合收益总额
  - `compnetexpe` (number)：赔付支出净额
  - `conopernprofit` (number)：持续经营净利润
  - `contress` (number)：提取保险合同准备金净额
  - `cpltohinco` (number)：（二）以后将重分类进损益的其他综合收益
  - `creditimplosseprofit` (number)：信用减值损失
  - `custinco` (number)：托管收益
  - `deveexpe` (number)：研发费用
  - `dilutedeps` (number)：稀释每股收益
  - `earnprem` (number)：已赚保费
  - `epocfhgl` (number)：现金流量套期损益的有效部分
  - `equmcpothinco` (number)：权益法下不能转损益的其他综合收益
  - `euqmicolothinco` (number)：权益法下可转损益的其他综合收益
  - `exchggain` (number)：汇兑收益
  - `finassintoothinco` (number)：金融资产重分类计入其他综合收益的金额
  - `finexpe` (number)：财务费用
  - `futuloss` (number)：期货损益
  - `hedcashflow` (number)：现金流量套期储备
  - `htmccinaforsfv` (number)：持有至到期投资重分类为可供出售金融资产损益
  - `incotaxexpe` (number)：所得税费用
  - `inteexpe` (number)：利息支出
  - `inteinco` (number)：利息收入
  - `inteincoopcost` (number)：利息收入
  - `interestexpense` (number)：利息费用
  - `inveinco` (number)：投资收益
  - `manaexpe` (number)：管理费用
  - `mergeformnetprof` (number)：被合并方在合并前实现净利润
  - `minysharinco` (number)：归属于少数股东的其他综合收益
  - `minysharincoamt` (number)：归属于少数股东的综合收益总额
  - `minysharrigh` (number)：少数股东损益
  - `ncpothinco` (number)：（一）以后不能重分类进损益的其他综合收益
  - `netexpohedinc` (number)：净敞口套期收益
  - `netprofit` (number)：净利润
  - `noncassetsdisi` (number)：非流动资产处置利得
  - `noncassetsdisl` (number)：非流动资产处置损失
  - `nonoexpe` (number)：营业外支出
  - `nonoreve` (number)：营业外收入
  - `othdebtinvcredimpr` (number)：其他债权投资信用减值准备
  - `othdebtinvfaval` (number)：其他债权投资公允价值变动
  - `othequinfaval` (number)：其他权益工具投资公允价值变动
  - `otherbizcost` (number)：其他业务成本
  - `otherbizinco` (number)：其他业务收入
  - `otherbizprof` (number)：其他业务利润
  - `othercompinco` (number)：其他综合收益
  - `othercpltohinco` (number)：其他
  - `otherinco` (number)：其他收益
  - `parecompinco` (number)：归属于母公司所有者的其他综合收益
  - `parecompincoamt` (number)：归属于母公司所有者的综合收益总额
  - `parenetp` (number)：归属于母公司所有者的净利润
  - `perprofit` (number)：营业利润
  - `polidiviexpe` (number)：保单红利支出
  - `pounexpe` (number)：手续费及佣金支出
  - `pouninco` (number)：手续费及佣金收入
  - `realsale` (number)：房地产销售收入
  - `realsalecost` (number)：房地产销售成本
  - `reinexpe` (number)：分保费用
  - `salesexpe` (number)：销售费用
  - `subsidyincome` (number)：补贴收入
  - `surrgold` (number)：退保金
  - `tdiffforcur` (number)：外币财务报表折算差额
  - `teropernprofit` (number)：终止经营净利润
  - `totprofit` (number)：利润总额
  - `unreinveloss` (number)：未确认投资损失
  - `valuechgloss` (number)：公允价值变动收益
  - `amortizcostassetssapi_tongbi` (number)：amortizcostassetssapi 同比
  - `asseimpalossprofit_tongbi` (number)：asseimpalossprofit 同比
  - `assetsdislinco_tongbi` (number)：assetsdislinco 同比
  - `assoinveprof_tongbi` (number)：assoinveprof 同比
  - `basiceps_tongbi` (number)：basiceps 同比
  - `bizcost_tongbi` (number)：bizcost 同比
  - `bizinco_tongbi` (number)：bizinco 同比
  - `biztax_tongbi` (number)：biztax 同比
  - `biztotcost_tongbi` (number)：biztotcost 同比
  - `biztotinco_tongbi` (number)：biztotinco 同比
  - `cinaforsfv_tongbi` (number)：cinaforsfv 同比
  - `cinalibofrbp_tongbi` (number)：cinalibofrbp 同比
  - `compcreditfaval_tongbi` (number)：compcreditfaval 同比
  - `compincoamt_tongbi` (number)：compincoamt 同比
  - `compnetexpe_tongbi` (number)：compnetexpe 同比
  - `conopernprofit_tongbi` (number)：conopernprofit 同比
  - `contress_tongbi` (number)：contress 同比
  - `cpltohinco_tongbi` (number)：cpltohinco 同比
  - `creditimplosseprofit_tongbi` (number)：creditimplosseprofit 同比
  - `custinco_tongbi` (number)：custinco 同比
  - `deveexpe_tongbi` (number)：deveexpe 同比
  - `dilutedeps_tongbi` (number)：dilutedeps 同比
  - `earnprem_tongbi` (number)：earnprem 同比
  - `epocfhgl_tongbi` (number)：epocfhgl 同比
  - `equmcpothinco_tongbi` (number)：equmcpothinco 同比
  - `euqmicolothinco_tongbi` (number)：euqmicolothinco 同比
  - `exchggain_tongbi` (number)：exchggain 同比
  - `finassintoothinco_tongbi` (number)：finassintoothinco 同比
  - `finexpe_tongbi` (number)：finexpe 同比
  - `futuloss_tongbi` (number)：futuloss 同比
  - `hedcashflow_tongbi` (number)：hedcashflow 同比
  - `htmccinaforsfv_tongbi` (number)：htmccinaforsfv 同比
  - `incotaxexpe_tongbi` (number)：incotaxexpe 同比
  - `inteexpe_tongbi` (number)：inteexpe 同比
  - `inteinco_tongbi` (number)：inteinco 同比
  - `inteincoopcost_tongbi` (number)：inteincoopcost 同比
  - `interestexpense_tongbi` (number)：interestexpense 同比
  - `inveinco_tongbi` (number)：inveinco 同比
  - `manaexpe_tongbi` (number)：manaexpe 同比
  - `mergeformnetprof_tongbi` (number)：mergeformnetprof 同比
  - `minysharinco_tongbi` (number)：minysharinco 同比
  - `minysharincoamt_tongbi` (number)：minysharincoamt 同比
  - `minysharrigh_tongbi` (number)：minysharrigh 同比
  - `ncpothinco_tongbi` (number)：ncpothinco 同比
  - `netexpohedinc_tongbi` (number)：netexpohedinc 同比
  - `netprofit_tongbi` (number)：netprofit 同比
  - `noncassetsdisi_tongbi` (number)：noncassetsdisi 同比
  - `noncassetsdisl_tongbi` (number)：noncassetsdisl 同比
  - `nonoexpe_tongbi` (number)：nonoexpe 同比
  - `nonoreve_tongbi` (number)：nonoreve 同比
  - `othdebtinvcredimpr_tongbi` (number)：othdebtinvcredimpr 同比
  - `othdebtinvfaval_tongbi` (number)：othdebtinvfaval 同比
  - `othequinfaval_tongbi` (number)：othequinfaval 同比
  - `otherbizcost_tongbi` (number)：otherbizcost 同比
  - `otherbizinco_tongbi` (number)：otherbizinco 同比
  - `otherbizprof_tongbi` (number)：otherbizprof 同比
  - `othercompinco_tongbi` (number)：othercompinco 同比
  - `othercpltohinco_tongbi` (number)：othercpltohinco 同比
  - `otherinco_tongbi` (number)：otherinco 同比
  - `parecompinco_tongbi` (number)：parecompinco 同比
  - `parecompincoamt_tongbi` (number)：parecompincoamt 同比
  - `parenetp_tongbi` (number)：parenetp 同比
  - `perprofit_tongbi` (number)：perprofit 同比
  - `polidiviexpe_tongbi` (number)：polidiviexpe 同比
  - `pounexpe_tongbi` (number)：pounexpe 同比
  - `pouninco_tongbi` (number)：pouninco 同比
  - `realsale_tongbi` (number)：realsale 同比
  - `realsalecost_tongbi` (number)：realsalecost 同比
  - `reinexpe_tongbi` (number)：reinexpe 同比
  - `salesexpe_tongbi` (number)：salesexpe 同比
  - `subsidyincome_tongbi` (number)：subsidyincome 同比
  - `surrgold_tongbi` (number)：surrgold 同比
  - `tdiffforcur_tongbi` (number)：tdiffforcur 同比
  - `teropernprofit_tongbi` (number)：teropernprofit 同比
  - `totprofit_tongbi` (number)：totprofit 同比
  - `unreinveloss_tongbi` (number)：unreinveloss 同比
  - `valuechgloss_tongbi` (number)：valuechgloss 同比

### 资产负债表(数据源C) — `get_ch_si_stock_fin_balance_sheet`
分类：财务数据

  - `report_period` (string)：报告期, YYYY-MM-DD
  - `report_name` (string)：报告名称
  - `announcement_date` (string)：公告日期, YYYY-MM-DD
  - `currency` (string)：货币
  - `report_type` (string)：报表类型
  - `data_source` (string)：数据来源
  - `is_audit` (string)：是否审计
  - `accheldfors` (number)：划分为持有待售的资产
  - `accopaya` (number)：应付账款
  - `accorece` (number)：应收账款
  - `accrexpe` (number)：预提费用
  - `accudepr` (number)：累计折旧
  - `actitradsecu` (number)：代理买卖证券款
  - `actiundesecu` (number)：代理承销证券款
  - `advapaym` (number)：预收款项
  - `amortizcostassets` (number)：以摊余成本计量的金融资产
  - `avaisellasse` (number)：可供出售金融资产
  - `bdspaya` (number)：应付债券
  - `bdspayaperbond` (number)：应付债券：永续债
  - `bdspayaprest` (number)：应付债券：优先股
  - `capisurp` (number)：资本公积
  - `cenbankborr` (number)：向中央银行借款
  - `comasse` (number)：公益性生物资产
  - `consprog` (number)：在建工程
  - `consprogtot` (number)：在建工程合计
  - `contractasset` (number)：合同资产
  - `contractliab` (number)：合同负债
  - `copepoun` (number)：应付手续费及佣金
  - `copewithreinrece` (number)：应付分保账款
  - `copeworkersal` (number)：应付职工薪酬
  - `curfds` (number)：货币资金
  - `curtrandiff` (number)：外币报表折算差额
  - `defeincotaxliab` (number)：递延所得税负债
  - `defereve` (number)：一年内的递延收益
  - `defetaxasset` (number)：递延所得税资产
  - `deposit` (number)：吸收存款及同业存放
  - `derifinaasset` (number)：衍生金融资产
  - `deriliab` (number)：衍生金融负债
  - `deveexpe` (number)：开发支出
  - `dividrece` (number)：应收股利
  - `divipaya` (number)：应付股利
  - `dometicksett` (number)：国内票证结算
  - `duenoncliab` (number)：一年内到期的非流动负债
  - `engimate` (number)：工程物资
  - `equiinve` (number)：长期股权投资
  - `expecurrliab` (number)：预计流动负债
  - `expenoncliab` (number)：预计非流动负债
  - `expinoncurrasset` (number)：一年内到期的非流动资产
  - `expotaxrebarece` (number)：应收出口退税
  - `fairvalueassets` (number)：以公允价值计量且其变动计入其他综合收益的金融资产
  - `fdsborr` (number)：拆入资金
  - `fixedasseclea` (number)：固定资产清理
  - `fixedassecleatot` (number)：固定资产及清理合计
  - `fixedasseimmo` (number)：固定资产原值
  - `fixedasseimpa` (number)：固定资产减值准备
  - `fixedassenet` (number)：固定资产净额
  - `fixedassenetw` (number)：固定资产净值
  - `generiskrese` (number)：一般风险准备
  - `goodwill` (number)：商誉
  - `holdinvedue` (number)：债权投资
  - `hydrasset` (number)：油气资产
  - `insucontrese` (number)：保险合同准备金
  - `intaasset` (number)：无形资产
  - `intelpay` (number)：内部应付款
  - `intelrece` (number)：内部应收款
  - `intepaya` (number)：应付利息
  - `interece` (number)：应收利息
  - `inteticksett` (number)：国际票证结算
  - `inve` (number)：存货
  - `inveprop` (number)：投资性房地产
  - `lcopeworkersal` (number)：长期应付职工薪酬
  - `leaseliab` (number)：租赁负债
  - `lendandloan` (number)：发放贷款及垫款
  - `liabheldfors` (number)：划分为持有待售的负债
  - `logprepexpe` (number)：长期待摊费用
  - `longborr` (number)：长期借款
  - `longdefeinco` (number)：长期递延收益
  - `longpaya` (number)：长期应付款
  - `longpayatot` (number)：长期应付款合计
  - `longrece` (number)：长期应收款
  - `margrece` (number)：应收保证金
  - `margrequ` (number)：应付保证金
  - `minysharrigh` (number)：少数股东权益
  - `notesaccopaya` (number)：应付票据及应付账款
  - `notesaccorece` (number)：应收票据及应收账款
  - `notespaya` (number)：应付票据
  - `notesrece` (number)：应收票据
  - `ocl` (number)：其他综合收益
  - `othdebtinvest` (number)：其他债权投资
  - `othequin` (number)：其他权益工具
  - `othequininvest` (number)：其他权益工具投资
  - `othercurrasse` (number)：其他流动资产
  - `othercurreliabi` (number)：其他流动负债
  - `otherfeepaya` (number)：其他应交款
  - `otherlonginve` (number)：其他长期投资
  - `othernoncasse` (number)：其他非流动资产
  - `othernoncfinasse` (number)：其他非流动金融资产
  - `othernoncliabi` (number)：其他非流动负债
  - `otherpay` (number)：其他应付款
  - `otherpaytot` (number)：其他应付款合计
  - `otherrece` (number)：其他应收款
  - `otherrecetot` (number)：其他应收款(合计)
  - `paidincapi` (number)：实收资本(或股本)
  - `paresharrigh` (number)：归属于母公司股东权益合计
  - `perbond` (number)：永续债
  - `plac` (number)：拆出资金
  - `premrece` (number)：应收保费
  - `prep` (number)：预付款项
  - `prepexpe` (number)：待摊费用
  - `prest` (number)：优先股
  - `prodasse` (number)：生产性生物资产
  - `purcresaasset` (number)：买入返售金融资产
  - `recfinanc` (number)：应收款项融资
  - `reincontrese` (number)：应收分保合同准备金
  - `reinrece` (number)：应收分保账款
  - `rese` (number)：盈余公积
  - `righaggr` (number)：所有者权益(或股东权益)合计
  - `ruseassets` (number)：使用权资产
  - `sellrepasse` (number)：卖出回购金融资产款
  - `settresedepo` (number)：结算备付金
  - `shorttermbdspaya` (number)：应付短期债券
  - `shorttermborr` (number)：短期借款
  - `specpaya` (number)：专项应付款
  - `specrese` (number)：专项储备
  - `subsrece` (number)：应收补贴款
  - `taxespaya` (number)：应交税费
  - `topaycashdivi` (number)：拟分配现金股利
  - `totalcurrliab` (number)：流动负债合计
  - `totalnoncassets` (number)：非流动资产合计
  - `totalnoncliab` (number)：非流动负债合计
  - `totasset` (number)：资产总计
  - `totcurrasset` (number)：流动资产合计
  - `totliab` (number)：负债合计
  - `totliabsharequi` (number)：负债和所有者权益(或股东权益)总计
  - `tradfinasset` (number)：交易性金融资产
  - `tradfinliab` (number)：交易性金融负债
  - `tradshartrad` (number)：股权分置流通权
  - `treastk` (number)：减:库存股
  - `undiprof` (number)：未分配利润
  - `unreinveloss` (number)：未确定的投资损失
  - `unseg` (number)：待处理流动资产损益
  - `warliabrese` (number)：担保责任赔偿准备金
  - `accheldfors_tongbi` (number)：accheldfors 同比
  - `accopaya_tongbi` (number)：accopaya 同比
  - `accorece_tongbi` (number)：accorece 同比
  - `accrexpe_tongbi` (number)：accrexpe 同比
  - `accudepr_tongbi` (number)：accudepr 同比
  - `actitradsecu_tongbi` (number)：actitradsecu 同比
  - `actiundesecu_tongbi` (number)：actiundesecu 同比
  - `advapaym_tongbi` (number)：advapaym 同比
  - `amortizcostassets_tongbi` (number)：amortizcostassets 同比
  - `avaisellasse_tongbi` (number)：avaisellasse 同比
  - `bdspaya_tongbi` (number)：bdspaya 同比
  - `bdspayaperbond_tongbi` (number)：bdspayaperbond 同比
  - `bdspayaprest_tongbi` (number)：bdspayaprest 同比
  - `capisurp_tongbi` (number)：capisurp 同比
  - `cenbankborr_tongbi` (number)：cenbankborr 同比
  - `comasse_tongbi` (number)：comasse 同比
  - `consprog_tongbi` (number)：consprog 同比
  - `consprogtot_tongbi` (number)：consprogtot 同比
  - `contractasset_tongbi` (number)：contractasset 同比
  - `contractliab_tongbi` (number)：contractliab 同比
  - `copepoun_tongbi` (number)：copepoun 同比
  - `copewithreinrece_tongbi` (number)：copewithreinrece 同比
  - `copeworkersal_tongbi` (number)：copeworkersal 同比
  - `curfds_tongbi` (number)：curfds 同比
  - `curtrandiff_tongbi` (number)：curtrandiff 同比
  - `defeincotaxliab_tongbi` (number)：defeincotaxliab 同比
  - `defereve_tongbi` (number)：defereve 同比
  - `defetaxasset_tongbi` (number)：defetaxasset 同比
  - `deposit_tongbi` (number)：deposit 同比
  - `derifinaasset_tongbi` (number)：derifinaasset 同比
  - `deriliab_tongbi` (number)：deriliab 同比
  - `deveexpe_tongbi` (number)：deveexpe 同比
  - `dividrece_tongbi` (number)：dividrece 同比
  - `divipaya_tongbi` (number)：divipaya 同比
  - `dometicksett_tongbi` (number)：dometicksett 同比
  - `duenoncliab_tongbi` (number)：duenoncliab 同比
  - `engimate_tongbi` (number)：engimate 同比
  - `equiinve_tongbi` (number)：equiinve 同比
  - `expecurrliab_tongbi` (number)：expecurrliab 同比
  - `expenoncliab_tongbi` (number)：expenoncliab 同比
  - `expinoncurrasset_tongbi` (number)：expinoncurrasset 同比
  - `expotaxrebarece_tongbi` (number)：expotaxrebarece 同比
  - `fairvalueassets_tongbi` (number)：fairvalueassets 同比
  - `fdsborr_tongbi` (number)：fdsborr 同比
  - `fixedasseclea_tongbi` (number)：fixedasseclea 同比
  - `fixedassecleatot_tongbi` (number)：fixedassecleatot 同比
  - `fixedasseimmo_tongbi` (number)：fixedasseimmo 同比
  - `fixedasseimpa_tongbi` (number)：fixedasseimpa 同比
  - `fixedassenet_tongbi` (number)：fixedassenet 同比
  - `fixedassenetw_tongbi` (number)：fixedassenetw 同比
  - `generiskrese_tongbi` (number)：generiskrese 同比
  - `goodwill_tongbi` (number)：goodwill 同比
  - `holdinvedue_tongbi` (number)：holdinvedue 同比
  - `hydrasset_tongbi` (number)：hydrasset 同比
  - `insucontrese_tongbi` (number)：insucontrese 同比
  - `intaasset_tongbi` (number)：intaasset 同比
  - `intelpay_tongbi` (number)：intelpay 同比
  - `intelrece_tongbi` (number)：intelrece 同比
  - `intepaya_tongbi` (number)：intepaya 同比
  - `interece_tongbi` (number)：interece 同比
  - `inteticksett_tongbi` (number)：inteticksett 同比
  - `inve_tongbi` (number)：inve 同比
  - `inveprop_tongbi` (number)：inveprop 同比
  - `lcopeworkersal_tongbi` (number)：lcopeworkersal 同比
  - `leaseliab_tongbi` (number)：leaseliab 同比
  - `lendandloan_tongbi` (number)：lendandloan 同比
  - `liabheldfors_tongbi` (number)：liabheldfors 同比
  - `logprepexpe_tongbi` (number)：logprepexpe 同比
  - `longborr_tongbi` (number)：longborr 同比
  - `longdefeinco_tongbi` (number)：longdefeinco 同比
  - `longpaya_tongbi` (number)：longpaya 同比
  - `longpayatot_tongbi` (number)：longpayatot 同比
  - `longrece_tongbi` (number)：longrece 同比
  - `margrece_tongbi` (number)：margrece 同比
  - `margrequ_tongbi` (number)：margrequ 同比
  - `minysharrigh_tongbi` (number)：minysharrigh 同比
  - `notesaccopaya_tongbi` (number)：notesaccopaya 同比
  - `notesaccorece_tongbi` (number)：notesaccorece 同比
  - `notespaya_tongbi` (number)：notespaya 同比
  - `notesrece_tongbi` (number)：notesrece 同比
  - `ocl_tongbi` (number)：ocl 同比
  - `othdebtinvest_tongbi` (number)：othdebtinvest 同比
  - `othequin_tongbi` (number)：othequin 同比
  - `othequininvest_tongbi` (number)：othequininvest 同比
  - `othercurrasse_tongbi` (number)：othercurrasse 同比
  - `othercurreliabi_tongbi` (number)：othercurreliabi 同比
  - `otherfeepaya_tongbi` (number)：otherfeepaya 同比
  - `otherlonginve_tongbi` (number)：otherlonginve 同比
  - `othernoncasse_tongbi` (number)：othernoncasse 同比
  - `othernoncfinasse_tongbi` (number)：othernoncfinasse 同比
  - `othernoncliabi_tongbi` (number)：othernoncliabi 同比
  - `otherpay_tongbi` (number)：otherpay 同比
  - `otherpaytot_tongbi` (number)：otherpaytot 同比
  - `otherrece_tongbi` (number)：otherrece 同比
  - `otherrecetot_tongbi` (number)：otherrecetot 同比
  - `paidincapi_tongbi` (number)：paidincapi 同比
  - `paresharrigh_tongbi` (number)：paresharrigh 同比
  - `perbond_tongbi` (number)：perbond 同比
  - `plac_tongbi` (number)：plac 同比
  - `premrece_tongbi` (number)：premrece 同比
  - `prep_tongbi` (number)：prep 同比
  - `prepexpe_tongbi` (number)：prepexpe 同比
  - `prest_tongbi` (number)：prest 同比
  - `prodasse_tongbi` (number)：prodasse 同比
  - `purcresaasset_tongbi` (number)：purcresaasset 同比
  - `recfinanc_tongbi` (number)：recfinanc 同比
  - `reincontrese_tongbi` (number)：reincontrese 同比
  - `reinrece_tongbi` (number)：reinrece 同比
  - `rese_tongbi` (number)：rese 同比
  - `righaggr_tongbi` (number)：righaggr 同比
  - `ruseassets_tongbi` (number)：ruseassets 同比
  - `sellrepasse_tongbi` (number)：sellrepasse 同比
  - `settresedepo_tongbi` (number)：settresedepo 同比
  - `shorttermbdspaya_tongbi` (number)：shorttermbdspaya 同比
  - `shorttermborr_tongbi` (number)：shorttermborr 同比
  - `specpaya_tongbi` (number)：specpaya 同比
  - `specrese_tongbi` (number)：specrese 同比
  - `subsrece_tongbi` (number)：subsrece 同比
  - `taxespaya_tongbi` (number)：taxespaya 同比
  - `topaycashdivi_tongbi` (number)：topaycashdivi 同比
  - `totalcurrliab_tongbi` (number)：totalcurrliab 同比
  - `totalnoncassets_tongbi` (number)：totalnoncassets 同比
  - `totalnoncliab_tongbi` (number)：totalnoncliab 同比
  - `totasset_tongbi` (number)：totasset 同比
  - `totcurrasset_tongbi` (number)：totcurrasset 同比
  - `totliab_tongbi` (number)：totliab 同比
  - `totliabsharequi_tongbi` (number)：totliabsharequi 同比
  - `tradfinasset_tongbi` (number)：tradfinasset 同比
  - `tradfinliab_tongbi` (number)：tradfinliab 同比
  - `tradshartrad_tongbi` (number)：tradshartrad 同比
  - `treastk_tongbi` (number)：treastk 同比
  - `undiprof_tongbi` (number)：undiprof 同比
  - `unreinveloss_tongbi` (number)：unreinveloss 同比
  - `unseg_tongbi` (number)：unseg 同比
  - `warliabrese_tongbi` (number)：warliabrese 同比

### 现金流表(数据源C) — `get_ch_si_stock_fin_cash_flow`
分类：财务数据

  - `report_period` (string)：报告期, YYYY-MM-DD
  - `report_name` (string)：报告名称
  - `announcement_date` (string)：公告日期, YYYY-MM-DD
  - `currency` (string)：货币
  - `report_type` (string)：报表类型
  - `data_source` (string)：数据来源
  - `is_audit` (string)：是否审计
  - `acquassetcash` (number)：购建固定资产、无形资产和其他长期资产所支付的现金
  - `bankloannetincr` (number)：向中央银行借款净增加额
  - `bizcashinfl` (number)：经营活动现金流入小计
  - `bizcashoutf` (number)：经营活动现金流出小计
  - `cashfinalbala` (number)：现金的期末余额
  - `cashnetr` (number)：现金及现金等价物净增加额
  - `cashopenbala` (number)：现金的期初余额
  - `charintecash` (number)：收取利息、手续费及佣金的现金
  - `chgexchgchgs` (number)：汇率变动对现金及现金等价物的影响
  - `debtpaycash` (number)：偿还债务支付的现金
  - `deponetr` (number)：客户存款和同业存放款项净增加额
  - `dispfinanetincrinve` (number)：处置可供出售金融资产净增加额
  - `disptradnetincr` (number)：处置交易性金融资产净增加额
  - `diviprofpaycash` (number)：分配股利、利润或偿付利息所支付的现金
  - `equfinalbala` (number)：现金等价物的期末余额
  - `equopenbala` (number)：现金等价物的期初余额
  - `fdsborrnetr` (number)：拆入资金净增加额
  - `finalcashbala` (number)：期末现金及现金等价物余额
  - `fincashinfl` (number)：筹资活动现金流入小计
  - `fincashoutf` (number)：筹资活动现金流出小计
  - `fininstnetr` (number)：向其他金融机构拆入资金净增加额
  - `finnetcflow` (number)：筹资活动产生的现金流量净额
  - `finrelacash` (number)：支付其他与筹资活动有关的现金
  - `fixedassetnetc` (number)：处置固定资产、无形资产和其他长期资产所收回的现金净额
  - `incrcashpled` (number)：增加质押和定期存款所支付的现金
  - `inicashbala` (number)：期初现金及现金等价物余额
  - `insnetc` (number)：收到再保险业务现金净额
  - `inspremcash` (number)：收到原保险合同保费取得的现金
  - `invcashinfl` (number)：投资活动现金流入小计
  - `invcashoutf` (number)：投资活动现金流出小计
  - `inveretugetcash` (number)：取得投资收益收到的现金
  - `invnetcashflow` (number)：投资活动产生的现金流量净额
  - `invpayc` (number)：投资所支付的现金
  - `invrececash` (number)：吸收投资收到的现金
  - `issbdrececash` (number)：发行债券收到的现金
  - `labopayc` (number)：购买商品、接受劳务支付的现金
  - `laborgetcash` (number)：销售商品、提供劳务收到的现金
  - `loannetr` (number)：质押贷款净增加额
  - `loansnetr` (number)：客户贷款及垫款净增加额
  - `mananetr` (number)：经营活动产生的现金流量净额
  - `payacticash` (number)：支付的其他与经营活动有关的现金
  - `paycompgold` (number)：支付原保险合同赔付款项的现金
  - `paydivicash` (number)：支付保单红利的现金
  - `payintecash` (number)：支付利息、手续费及佣金的现金
  - `payinvecash` (number)：支付的其他与投资活动有关的现金
  - `paytax` (number)：支付的各项税费
  - `payworkcash` (number)：支付给职工以及为职工支付的现金
  - `recefincash` (number)：收到其他与筹资活动有关的现金
  - `recefromloan` (number)：取得借款收到的现金
  - `receinvcash` (number)：收到的其他与投资活动有关的现金
  - `receotherbizcash` (number)：收到的其他与经营活动有关的现金
  - `reducashpled` (number)：减少质押和定期存款所收到的现金
  - `repnetincr` (number)：回购业务资金净增加额
  - `savinetr` (number)：保户储金及投资款净增加额
  - `subsnetc` (number)：处置子公司及其他营业单位收到的现金净额
  - `subspaydivid` (number)：子公司支付给少数股东的股利、利润
  - `subspaynetcash` (number)：取得子公司及其他营业单位支付的现金净额
  - `subsrececash` (number)：子公司吸收少数股东投资收到的现金
  - `taxrefd` (number)：收到的税费返还
  - `tradepaymnetr` (number)：存放中央银行和同业款项净增加额
  - `withinvgetcash` (number)：收回投资所收到的现金
  - `acquassetcash_tongbi` (number)：acquassetcash 同比
  - `bankloannetincr_tongbi` (number)：bankloannetincr 同比
  - `bizcashinfl_tongbi` (number)：bizcashinfl 同比
  - `bizcashoutf_tongbi` (number)：bizcashoutf 同比
  - `cashfinalbala_tongbi` (number)：cashfinalbala 同比
  - `cashnetr_tongbi` (number)：cashnetr 同比
  - `cashopenbala_tongbi` (number)：cashopenbala 同比
  - `charintecash_tongbi` (number)：charintecash 同比
  - `chgexchgchgs_tongbi` (number)：chgexchgchgs 同比
  - `debtpaycash_tongbi` (number)：debtpaycash 同比
  - `deponetr_tongbi` (number)：deponetr 同比
  - `dispfinanetincrinve_tongbi` (number)：dispfinanetincrinve 同比
  - `disptradnetincr_tongbi` (number)：disptradnetincr 同比
  - `diviprofpaycash_tongbi` (number)：diviprofpaycash 同比
  - `equfinalbala_tongbi` (number)：equfinalbala 同比
  - `equopenbala_tongbi` (number)：equopenbala 同比
  - `fdsborrnetr_tongbi` (number)：fdsborrnetr 同比
  - `finalcashbala_tongbi` (number)：finalcashbala 同比
  - `fincashinfl_tongbi` (number)：fincashinfl 同比
  - `fincashoutf_tongbi` (number)：fincashoutf 同比
  - `fininstnetr_tongbi` (number)：fininstnetr 同比
  - `finnetcflow_tongbi` (number)：finnetcflow 同比
  - `finrelacash_tongbi` (number)：finrelacash 同比
  - `fixedassetnetc_tongbi` (number)：fixedassetnetc 同比
  - `incrcashpled_tongbi` (number)：incrcashpled 同比
  - `inicashbala_tongbi` (number)：inicashbala 同比
  - `insnetc_tongbi` (number)：insnetc 同比
  - `inspremcash_tongbi` (number)：inspremcash 同比
  - `invcashinfl_tongbi` (number)：invcashinfl 同比
  - `invcashoutf_tongbi` (number)：invcashoutf 同比
  - `inveretugetcash_tongbi` (number)：inveretugetcash 同比
  - `invnetcashflow_tongbi` (number)：invnetcashflow 同比
  - `invpayc_tongbi` (number)：invpayc 同比
  - `invrececash_tongbi` (number)：invrececash 同比
  - `issbdrececash_tongbi` (number)：issbdrececash 同比
  - `labopayc_tongbi` (number)：labopayc 同比
  - `laborgetcash_tongbi` (number)：laborgetcash 同比
  - `loannetr_tongbi` (number)：loannetr 同比
  - `loansnetr_tongbi` (number)：loansnetr 同比
  - `mananetr_tongbi` (number)：mananetr 同比
  - `payacticash_tongbi` (number)：payacticash 同比
  - `paycompgold_tongbi` (number)：paycompgold 同比
  - `paydivicash_tongbi` (number)：paydivicash 同比
  - `payintecash_tongbi` (number)：payintecash 同比
  - `payinvecash_tongbi` (number)：payinvecash 同比
  - `paytax_tongbi` (number)：paytax 同比
  - `payworkcash_tongbi` (number)：payworkcash 同比
  - `recefincash_tongbi` (number)：recefincash 同比
  - `recefromloan_tongbi` (number)：recefromloan 同比
  - `receinvcash_tongbi` (number)：receinvcash 同比
  - `receotherbizcash_tongbi` (number)：receotherbizcash 同比
  - `reducashpled_tongbi` (number)：reducashpled 同比
  - `repnetincr_tongbi` (number)：repnetincr 同比
  - `savinetr_tongbi` (number)：savinetr 同比
  - `subsnetc_tongbi` (number)：subsnetc 同比
  - `subspaydivid_tongbi` (number)：subspaydivid 同比
  - `subspaynetcash_tongbi` (number)：subspaynetcash 同比
  - `subsrececash_tongbi` (number)：subsrececash 同比
  - `taxrefd_tongbi` (number)：taxrefd 同比
  - `tradepaymnetr_tongbi` (number)：tradepaymnetr 同比
  - `withinvgetcash_tongbi` (number)：withinvgetcash 同比

### 个股财务核心指标(数据源B) — `get_ch_ea_stock_fin_key_indicators`
分类：财务数据

  - `basic_eps` (number)：基本每股收益(元) BASIC_EPS
  - `diluted_eps` (number)：稀释每股收益(元) DILUTED_EPS
  - `ttm_eps` (number)：TTM每股收益(元) EPS_TTM
  - `bvps` (number)：每股净资产(元) BPS
  - `ops_cash_per_share` (number)：每股经营现金流(元) PER_NETCASH_OPERATE
  - `ops_rev_per_share` (number)：每股营业收入(元) PER_OI
  - `total_revenue` (number)：营业总收入(元) OPERATE_INCOME
  - `revenue_yoy` (number)：营业总收入同比增长(%) OPERATE_INCOME_YOY
  - `revenue_qoq` (number)：营业总收入滚动环比增长(%) OPERATE_INCOME_QOQ
  - `gross_profit` (number)：毛利润(元) GROSS_PROFIT
  - `gp_yoy` (number)：毛利润同比增长(%) GROSS_PROFIT_YOY
  - `gp_qoq` (number)：毛利润滚动环比增长(%) GROSS_PROFIT_QOQ
  - `net_profit` (number)：归母净利润(元) HOLDER_PROFIT
  - `np_yoy` (number)：归母净利润同比增长(%) HOLDER_PROFIT_YOY
  - `np_qoq` (number)：归母净利润滚动环比增长(%) HOLDER_PROFIT_QOQ
  - `tax_to_profit` (number)：所得税/利润总额(%) TAX_EBT
  - `ops_cf_to_rev` (number)：经营现金流/营业收入(%) OCF_SALES
  - `avg_roe` (number)：平均净资产收益率(%) ROE_AVG
  - `ann_roe` (number)：年化净资产收益率(%) ROE_YEARLY
  - `roa` (number)：总资产净利率(%) ROA
  - `gross_margin` (number)：毛利率(%) GROSS_PROFIT_RATIO
  - `net_margin` (number)：净利率(%) NET_PROFIT_RATIO
  - `ann_roi` (number)：年化投资回报率(%) ROIC_YEARLY
  - `ar_turnover` (number)：应收账款周转率(次) 注意：原始数据中是周转天数
  - `inv_turnover` (number)：存货周转率(次) 注意：原始数据中是周转天数
  - `ca_turnover` (number)：流动资产周转率(次) 注意：原始数据中是周转天数
  - `ta_turnover` (number)：总资产周转率(次) 注意：原始数据中是周转天数
  - `current_ratio` (number)：流动比率(倍) CURRENT_RATIO
  - `curr_liab_ratio` (number)：流动负债/总负债(%) CURRENTDEBT_DEBT
  - `debt_ratio` (number)：资产负债率(%) DEBT_ASSET_RATIO
  - `equity_multi` (number)：权益乘数 EQUITY_MULTIPLIER
  - `equity_ratio` (number)：产权比率 EQUITY_RATIO
  - `tag_date` (string)：报告日期
  - `report_type` (string)：报告类型

### 个股资产负债表(数据源B) — `get_ch_ea_stock_fin_balance_sheet`
分类：财务数据

  - `secucode` (string)：股票代码(带市场)
  - `report_date` (string)：报告日期
  - `report_type` (string)：报告类型
  - `total_assets` (number)：总资产(元)
  - `fixed_asset` (number)：固定资产(元)
  - `monetaryfunds` (number)：货币资金(元)
  - `accounts_rece` (number)：应收账款(元)
  - `inventory` (number)：存货(元)
  - `total_liabilities` (number)：总负债(元)
  - `accounts_payable` (number)：应付账款(元)
  - `total_equity` (number)：股东权益合计(元)
  - `current_ratio` (number)：流动比率(%)
  - `debt_asset_ratio` (number)：资产负债率(%)
  - `fixed_assets` (number)：
  - `tag_date` (string)：
  - `cash_and_cb_deposits` (number)：
  - `interbank_deposits` (number)：
  - `precious_metals` (number)：
  - `funds_lent` (number)：
  - `derivative_assets` (number)：
  - `reverse_repo_assets` (number)：
  - `loans_and_advances` (number)：
  - `trading_assets` (number)：
  - `debt_investments` (number)：
  - `other_debt_investments` (number)：
  - `other_equity_investments` (number)：
  - `investment_property` (number)：
  - `right_of_use_assets` (number)：
  - `intangible_assets` (number)：
  - `goodwill` (number)：
  - `deferred_tax_assets` (number)：
  - `other_assets` (number)：
  - `cb_borrowings` (number)：
  - `interbank_funds` (number)：
  - `funds_borrowed` (number)：
  - `trading_liabilities` (number)：
  - `derivative_liabilities` (number)：
  - `repo_liabilities` (number)：
  - `customer_deposits` (number)：
  - `employee_payable` (number)：
  - `taxes_payable` (number)：
  - `provisions` (number)：
  - `bonds_payable` (number)：
  - `lease_liabilities` (number)：
  - `other_liabilities` (number)：
  - `share_capital` (number)：
  - `other_equity_instruments` (number)：
  - `preferred_shares` (number)：
  - `perpetual_bonds` (number)：
  - `capital_reserve` (number)：
  - `other_comprehensive_income` (number)：
  - `surplus_reserve` (number)：
  - `general_risk_reserve` (number)：
  - `retained_earnings` (number)：
  - `parent_company_equity` (number)：
  - `total_liab_and_equity` (number)：
  - `report_name` (string)：

### 个股利润表(数据源B) — `get_ch_ea_stock_fin_income_statements`
分类：财务数据

  - `secucode` (string)：股票代码(带市场)
  - `report_date` (string)：报告日期
  - `report_type` (string)：报告类型
  - `total_operate_income` (number)：营业总收入(元)
  - `total_operate_cost` (number)：营业总成本(元)
  - `operate_cost` (number)：营业成本(元)
  - `sale_expense` (number)：销售费用(元)
  - `manage_expense` (number)：管理费用(元)
  - `finance_expense` (number)：财务费用(元)
  - `operate_profit` (number)：营业利润(元)
  - `total_profit` (number)：利润总额(元)
  - `income_tax` (number)：所得税(元)
  - `parent_netprofit` (number)：归母净利润(元)
  - `deduct_parent_netprofit` (number)：扣非归母净利润(元)

### 个股现金流量表(数据源B) — `get_ch_ea_stock_fin_cash_flow`
分类：财务数据

  - `secucode` (string)：股票代码(带市场)
  - `report_date` (string)：报告日期
  - `report_type` (string)：报告类型
  - `netcash_operate` (number)：经营活动现金流净额(元)
  - `sales_services` (number)：销售商品收到现金(元)
  - `netcash_invest` (number)：投资活动现金流净额(元)
  - `construct_long_asset` (number)：购建固定资产支付(元)
  - `netcash_finance` (number)：筹资活动现金流净额(元)
  - `cce_add` (number)：现金净增加额(元)
  - `pay_staff_cash` (number)：

### 重点资讯新闻 — `get_core_new`
分类：新闻资讯

  - `key` ()：values
  - `date` (string)：查询日期
  - `data` ()：当日新闻列表
      - `title` (string)：标题
      - `date` (string)：发布日期
      - `content` (string)：正文
  - `title` (string)：标题
  - `content` (string)：正文
  - `new_id` (string)：

### 国内主要新闻 — `get_domestic_financial_news`
分类：新闻资讯

  - `key` ()：values
  - `date` (string)：查询日期
  - `data` ()：当日新闻列表
      - `title` (string)：标题
      - `date` (string)：发布日期
      - `content` (string)：正文
  - `title` (string)：标题
  - `content` (string)：正文
  - `new_id` (string)：

### 国际主要新闻 — `get_global_financial_news`
分类：新闻资讯

  - `key` ()：values
  - `date` (string)：查询日期
  - `data` ()：当日新闻列表
      - `title` (string)：标题
      - `date` (string)：发布日期
      - `content` (string)：正文
  - `title` (string)：标题
  - `content` (string)：正文
  - `new_id` (string)：

### 时评类新闻 — `get_options_news`
分类：新闻资讯

  - `key` ()：values
  - `date` (string)：查询日期
  - `data` ()：当日新闻列表
      - `title` (string)：标题
      - `date` (string)：发布日期
      - `content` (string)：正文
  - `title` (string)：标题
  - `content` (string)：正文
  - `new_id` (string)：

### 个股新闻 — `get_ch_stock_month_news`
分类：新闻资讯

  - `title` (string)：标题
  - `date` (string)：查询日期
  - `content` (string)：正文
  - `new_id` (string)：

### 财经快讯(数据源sn) — `get_ch_sn_kx`
分类：新闻资讯

  - `date` (string)：日期 YYYY-MM-DD
  - `data` (array<object>)：
      - `id` (string)：快讯唯一ID
      - `title` (string)：标题
      - `content` (string)：正文全文
      - `time_ms` (string)：发布时间(毫秒时间戳)
      - `source` (string)：
      - `tags_json` (string)：标签JSON，包含话题标签和关联股票信息
      - `is_red` (integer)：
      - `is_top` (integer)：

### 财经快讯(数据源A) — `get_ch_sa_kx`
分类：新闻资讯

  - `date` (string)：日期
  - `data` (array<object>)：
      - `id` (string)：
      - `content` (string)：快讯内容
      - `time_ms` (string)：时间戳字符串
      - `source` (string)：
      - `tags_json` (string)：关联的标签列表
      - `title` (string)：标题
      - `is_red` (integer)：
      - `is_top` (integer)：

### 订阅可转债实时行情通道 — `subscribe_ch_kzz_real`
分类：可转债

  - `time` (string)：数据时间
  - `code` (string)：
  - `close` (number)：当前价
  - `last_close` (number)：昨日收盘价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `low` (number)：今日最低价
  - `volume` (integer)：成交量
  - `amount` (number)：成交额（元）
  - `buy_five` (array<number>)：买五档价
  - `buy_five_vol` (array<integer>)：买五档量
  - `sell_five` (array<number>)：卖五档价
  - `sell_five_vol` (array<integer>)：卖五档量
  - `turnover` (number)：换手率（%）
  - `volume_ratio` (number)：量比
  - `bid_ask_ratio` (number)：委比（%）
  - `inst_aggressive_buy_amount` (number)：主力主动净买额（万元）
  - `inst_net_amount` (number)：主力净流入（万元）
  - `l2_total_buy_vol` (number)：总买量
  - `l2_total_sell_vol` (number)：总卖量
  - `l2_deal_tick_num` (integer)：L2逐笔成交数
  - `l2_order_tick_num` (integer)：L2逐笔委托数

### 获取可转债实时行情 — `get_ch_kzz_cur_real`
分类：可转债

  - `time` (string)：数据时间
  - `code` (string)：
  - `close` (number)：当前价
  - `last_close` (number)：昨日收盘价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `low` (number)：今日最低价
  - `volume` (integer)：成交量
  - `amount` (number)：成交额（元）
  - `buy_five` (array<number>)：买五档价
  - `buy_five_vol` (array<integer>)：买五档量
  - `sell_five` (array<number>)：卖五档价
  - `sell_five_vol` (array<integer>)：卖五档量
  - `turnover` (number)：换手率（%）
  - `volume_ratio` (number)：量比
  - `bid_ask_ratio` (number)：委比（%）
  - `inst_aggressive_buy_amount` (number)：主力主动净买额（万元）
  - `inst_net_amount` (number)：主力净流入（万元）
  - `l2_total_buy_vol` (number)：总买量
  - `l2_total_sell_vol` (number)：总卖量
  - `l2_deal_tick_num` (integer)：L2逐笔成交数
  - `l2_order_tick_num` (integer)：L2逐笔委托数

### 获取可转债列表 — `get_ch_kzz_stock`
分类：可转债

  - `code` (string)：可转债代码
  - `name` (string)：可转债名称
  - `outstanding_volume` (number)：未转股余额（万元）
  - `time_to_market` (string)：上市日期
  - `underlying_stock` (string)：正股代码
  - `convert_price` (number)：最新转股价（元）
  - `cur_rate` (number)：当期利率（%）
  - `put_back_price` (number)：回售价（元）
  - `convert_date` (string)：转股起始日
  - `end_price` (number)：到期赎回价（元）
  - `end_date` (string)：到期日期
  - `convert_rate` (number)：转股价值
  - `score` (string)：评分
  - `convert_code` (string)：转股代码
  - `underlying_stock_price` (number)：正股价（元）
  - `price` (number)：可转债现价（元）
  - `conversion_premium` (number)：转股溢价率（%）
  - `convert_value` (number)：转股价值（元）
  - `force_redeem_price` (number)：强赎触发价（元）
  - `main_score` (string)：主力评分
  - `real_value` (number)：
  - `expire_yield` (number)：
  - `redeem_date` (string)：赎回日期
  - `redeem_price` (number)：赎回价格（元）
  - `put_price` (number)：
  - `put_date` (string)：

### 可转债日K — `get_ch_kzz_stock_day_k`
分类：可转债

  - `date` (string)：交易日期（YYYY-MM-DD）
  - `open` (number)：开盘价（元）
  - `high` (number)：最高价（元）
  - `low` (number)：最低价（元）
  - `close` (number)：收盘价（元）
  - `last_close` (number)：昨收价（元）
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（元）
  - `turnover` (number)：换手率（%）

### 订阅单只可转债实时行情 — `subscribe_ch_kzz_real_single`
分类：可转债

  - `time` (string)：数据时间
  - `code` (string)：
  - `close` (number)：当前价
  - `last_close` (number)：昨日收盘价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `low` (number)：今日最低价
  - `volume` (integer)：成交量
  - `amount` (number)：成交额（元）
  - `buy_five` (array<number>)：买五档价
  - `buy_five_vol` (array<integer>)：买五档量
  - `sell_five` (array<number>)：卖五档价
  - `sell_five_vol` (array<integer>)：卖五档量
  - `turnover` (number)：换手率（%）
  - `volume_ratio` (number)：量比
  - `bid_ask_ratio` (number)：委比（%）
  - `inst_aggressive_buy_amount` (number)：主力主动净买额（万元）
  - `inst_net_amount` (number)：主力净流入（万元）
  - `l2_total_buy_vol` (number)：总买量
  - `l2_total_sell_vol` (number)：总卖量
  - `l2_deal_tick_num` (integer)：L2逐笔成交数
  - `l2_order_tick_num` (integer)：L2逐笔委托数

### 批量订阅可转债实时行情 — `subscribe_ch_kzz_real_batch`
分类：可转债

  - `time` (string)：数据时间
  - `code` (string)：
  - `close` (number)：当前价
  - `last_close` (number)：昨日收盘价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `low` (number)：今日最低价
  - `volume` (integer)：成交量
  - `amount` (number)：成交额（元）
  - `buy_five` (array<number>)：买五档价
  - `buy_five_vol` (array<integer>)：买五档量
  - `sell_five` (array<number>)：卖五档价
  - `sell_five_vol` (array<integer>)：卖五档量
  - `turnover` (number)：换手率（%）
  - `volume_ratio` (number)：量比
  - `bid_ask_ratio` (number)：委比（%）
  - `inst_aggressive_buy_amount` (number)：主力主动净买额（万元）
  - `inst_net_amount` (number)：主力净流入（万元）
  - `l2_total_buy_vol` (number)：总买量
  - `l2_total_sell_vol` (number)：总卖量
  - `l2_deal_tick_num` (integer)：L2逐笔成交数
  - `l2_order_tick_num` (integer)：L2逐笔委托数

### 获取ETF基金列表 — `get_ch_etf_stock_list`
分类：ETF

  - `code` (string)：代码
  - `name` (string)：名称
  - `shares_inside` (number)：场内份额（万份）
  - `shares_inside_date` (string)：场内份额的截至日期
  - `scale_inside` (number)：场内规模（元）
  - `scale_inside_date` (string)：场内规模截止日期
  - `establish_date` (string)：基金成立日期
  - `fee_rate` (string)：运作费率
  - `track_index` (string)：跟踪指数名称
  - `track_index_symbol` (string)：跟踪指数代码

### 获取ETF实时行情 — `get_ch_etf_real`
分类：ETF

  - `code` (string)：代码
  - `name` (string)：名称
  - `open` (number)：今开
  - `last_close` (number)：昨收
  - `price` (number)：现价/最新价
  - `high` (number)：当日最高
  - `low` (number)：当日最低
  - `bid_p1` (number)：买一价
  - `ask_p1` (number)：卖一价
  - `volume` (integer)：成交量（份）
  - `amount` (number)：成交额（元）
  - `bid1_v` (integer)：买1量
  - `bid1_p` (number)：买1价
  - `bid2_v` (integer)：买2量
  - `bid2_p` (number)：买2价
  - `bid3_v` (integer)：买3量
  - `bid3_p` (number)：买3价
  - `bid4_v` (integer)：买4量
  - `bid4_p` (number)：买4价
  - `bid5_v` (integer)：买5量
  - `bid5_p` (number)：买5价
  - `ask1_v` (integer)：卖1量
  - `ask1_p` (number)：卖1价
  - `ask2_v` (integer)：卖2量
  - `ask2_p` (number)：卖2价
  - `ask3_v` (integer)：卖3量
  - `ask3_p` (number)：卖3价
  - `ask4_v` (integer)：卖4量
  - `ask4_p` (number)：卖4价
  - `ask5_v` (integer)：卖5量
  - `ask5_p` (number)：卖5价
  - `date` (string)：日期
  - `time` (string)：时间
  - `status` (string)：交易状态
  - `after_status` (string)：
  - `after_volume` (integer)：
  - `after_amount` (number)：

### 获取ETF日K线 — `get_ch_etf_day_k`
分类：ETF

  - `close` (number)：收盘价
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期

### 订阅ETF实时行情 — `subscribe_ch_etf_real`
分类：ETF

  - `code` (string)：代码
  - `name` (string)：名称
  - `open` (number)：今开
  - `last_close` (number)：昨收
  - `price` (number)：现价/最新价
  - `high` (number)：当日最高
  - `low` (number)：当日最低
  - `bid_p1` (number)：买一价
  - `ask_p1` (number)：卖一价
  - `volume` (integer)：成交量（份）
  - `amount` (number)：成交额（元）
  - `bid1_v` (integer)：买1量
  - `bid1_p` (number)：买1价
  - `bid2_v` (integer)：买2量
  - `bid2_p` (number)：买2价
  - `bid3_v` (integer)：买3量
  - `bid3_p` (number)：买3价
  - `bid4_v` (integer)：买4量
  - `bid4_p` (number)：买4价
  - `bid5_v` (integer)：买5量
  - `bid5_p` (number)：买5价
  - `ask1_v` (integer)：卖1量
  - `ask1_p` (number)：卖1价
  - `ask2_v` (integer)：卖2量
  - `ask2_p` (number)：卖2价
  - `ask3_v` (integer)：卖3量
  - `ask3_p` (number)：卖3价
  - `ask4_v` (integer)：卖4量
  - `ask4_p` (number)：卖4价
  - `ask5_v` (integer)：卖5量
  - `ask5_p` (number)：卖5价
  - `date` (string)：日期
  - `time` (string)：时间
  - `status` (string)：交易状态
  - `after_status` (string)：
  - `after_volume` (integer)：
  - `after_amount` (number)：

### 中国年度GDP同比增长率 — `get_ch_gdp_yearly_growth`
分类：宏观数据

  - `previous` (string)：上一次公布的年度GDP增速
  - `consensus` (string)：市场预测的年度GDP增速（通常无预期）
  - `actual` (string)：当期实际公布的年度GDP增速（如"5"表示5%）
  - `pub_time` (string)：数据发布时间
  - `revised` (string)：对前值的修正值（通常无修正）
  - `date` (string)：数据对应的统计周期

### 中国季度GDP同比增长率 — `get_ch_gdp_quarter_rate`
分类：宏观数据

  - `previous` (string)：上一次公布的季度GDP同比增速
  - `consensus` (string)：市场预测的季度GDP同比增速（空表示无预期）
  - `actual` (string)：当期实际公布的季度GDP同比增速（如"5"表示5%）
  - `pub_time` (string)：数据发布时间
  - `revised` (string)：对前值的修正值（通常无修正）
  - `date` (string)：数据对应的统计周期

### 中国季度GDP环比增长率 — `get_ch_gdp_qoq_rate`
分类：宏观数据

  - `previous` (string)：上一次公布的季度GDP环比增速
  - `consensus` (string)：市场预测的季度GDP环比增速（通常无预期）
  - `actual` (string)：当期实际公布的季度GDP环比增速（如"1.3"表示1.3%）
  - `pub_time` (string)：数据发布时间
  - `revised` (string)：对前值的修正值（通常无修正）
  - `date` (string)：数据对应的统计周期

### 中国GDP 季度数据 — `get_ch_gdp_quarter_value`
分类：宏观数据

  - `previous` (string)：上一季度GDP总量，单位：亿
  - `date` (string)：数据对应的统计周期
  - `consensus` (string)：市场预测的季度GDP总量（空值表示无预期）
  - `actual` (string)：当期实际公布的季度GDP总量（如"334193"表示334193亿元）
  - `pub_time` (string)：数据发布时间
  - `revised` (string)：对前值的修正值（通常无修正）

### 中国GDP年度值 — `get_ch_gdp_year_value`
分类：宏观数据

  - `previous` (string)：上一季度GDP总量，单位：亿
  - `date` (string)：数据对应的统计周期
  - `consensus` (string)：市场预测的季度GDP总量（空值表示无预期）
  - `actual` (string)：当期实际公布的季度GDP总量（如"334193"表示334193亿元）
  - `pub_time` (string)：数据发布时间
  - `revised` (string)：对前值的修正值（通常无修正）

### 汇丰制造业PMI终值  — `get_hsbc_pmi_final`
分类：宏观数据

  - `previous` (string)：上一次公布的汇丰制造业PMI终值
  - `date` (string)：数据对应的统计周期
  - `consensus` (string)：市场预测的汇丰制造业PMI终值（空表示无预期）
  - `actual` (string)：当期实际公布的终值
  - `pub_time` (string)：数据发布时间
  - `revised` (string)：对前值的修正值（空表示未修正）

### 汇丰制造业PMI初值 — `get_hsbc_pmi_preliminary`
分类：宏观数据

  - `previous` (string)：上一次公布的汇丰制造业PMI初值
  - `date` (string)：数据对应的统计周期
  - `consensus` (string)：市场预测的汇丰制造业PMI初值（空表示无预期）
  - `actual` (string)：当期实际公布的初值
  - `pub_time` (string)：数据发布时间
  - `revised` (string)：对前值的修正值（空表示未修正）

### 中国全社会用电量同比 — `get_ch_electricity_use_history`
分类：宏观数据

  - `tag_date` (string)：发布日期
  - `attache_date` (string)：数据所属月份
  - `val` (string)：数值
  - `pre_val` (string)：前值
  - `except_val` (string)：预期值

### A股个股1分钟历史数据 — `a_stock_minute1_history`
分类：特色数据

  - （该接口无结构化返回字段定义）

### 当天严重异动个股 — `get_ch_stock_swing_today`
分类：特色数据

  - `name` (string)：股票名称
  - `symbol` (string)：带市场前缀的股票代码
  - `Code` (string)：股票代码
  - `day` (string)：数据日期
  - `percent` (number)：当日涨跌幅（%），可能缺失（为0）
  - `deviation` (number)：当前累计涨跌幅偏离值（%）
  - `days` (integer)：统计窗口天数
  - `change` (number)：触发所需涨幅（%），仅展示
  - `flag` (integer)：方向：1=涨，2=跌
  - `rule` (integer)：异动规则编号：1/2/3
  - `status` (integer)：触发状态：0=未触发，1=已触发
  - `status_desc` (string)：触发状态描述（含停牌日期）
  - `rule_desc` (string)：规则原文
  - `days_desc` (string)：天数描述（如 22日）
  - `day_desc` (string)：日期描述（当日/次日）
  - `stop_status` (integer)：停牌状态：0=正常，1=停牌

### 严重异动历史 — `get_ch_stock_swing_history`
分类：特色数据

  - `day` (string)：数据日期
  - `code` (string)：股票代码
  - `rule` (integer)：异动规则编号：1/2/3
  - `name` (string)：股票名称
  - `symbol` (string)：带市场前缀的股票代码
  - `percent` (number)：当日涨跌幅（%），可能缺失（为0）
  - `deviation` (number)：当前累计涨跌幅偏离值（%）
  - `days` (integer)：统计窗口天数
  - `change` (number)：触发所需涨幅（%），仅展示
  - `flag` (integer)：方向：1=涨，2=跌
  - `status` (integer)：触发状态：0=未触发，1=已触发
  - `status_desc` (string)：触发状态描述（含停牌日期）
  - `rule_desc` (string)：规则原文
  - `days_desc` (string)：天数描述（如 9日）
  - `day_desc` (string)：日期描述（当日/次日）
  - `stop_status` (integer)：停牌状态：0=正常，1=停牌

### 当天多次异动个股 — `get_ch_stock_multi_swing_today`
分类：特色数据

  - `symbol` (string)：带市场前缀的股票代码
  - `code` (string)：股票代码
  - `day` (string)：数据日期
  - `deviation` (number)：10日内最大偏离值（%）
  - `total` (integer)：10日内异动次数
  - `name` (string)：股票名称
  - `price` (number)：当前价格
  - `percent` (number)：当日涨跌幅（%）

### 隔夜委托榜 — `get_ch_gywt_today`
分类：特色数据

  - `code` (string)：6 位代码
  - `name` (string)：名称
  - `price` (number)：最新价（元）
  - `pct` (number)：涨跌幅（%）
  - `volume` (integer)：隔夜委托量（手）
  - `amount` (integer)：隔夜委托额（元）
  - `ratio` (integer)：今昨隔夜委托比

### 隔夜委托历史 — `get_ch_gywt_history`
分类：特色数据

  - `code` (string)：6 位代码
  - `name` (string)：名称
  - `price` (number)：最新价（元）
  - `pct` (number)：涨跌幅（%）
  - `volume` (integer)：隔夜委托量（手）
  - `amount` (integer)：隔夜委托额（元）
  - `ratio` (integer)：今昨隔夜委托比

### 财经日历 — `get_ch_finance_calendar`
分类：特色数据

  - `start` (string)：事件开始时间
  - `end` (string)：事件结束时间
  - `name` (string)：事件名称
  - `type` (string)：类型文字描述
  - `content` (string)：事件详情/说明（可选）
  - `sponsor` (string)：主办方（可选，多个逗号分隔）
  - `city` (string)：城市/国家/地区（可选）

### 个股两融数据 — `get_ch_stock_margin`
分类：特色数据

  - `date` (string)：交易日期
  - `rzrq_balance` (number)：两融余额（元）
  - `rz_balance` (number)：融资余额（元）
  - `rq_balance` (number)：融券余额（元）
  - `rz_buy` (number)：当日融资买入额（元）
  - `rq_sell_vol` (number)：当日融券卖出量（股/份）
  - `rz_net` (number)：当日融资净买入（元）

### 上交所两融数据 — `get_ch_sse_market_margin`
分类：特色数据

  - `market` (string)：市场代码（SSE 上交所 / SZSE 深交所）
  - `date` (string)：交易日期
  - `rz_mre` (number)：融资买入额：当日融资买入成交的金额（亿元）
  - `rz_ye` (number)：融资余额：截至当日收盘未偿还的融资负债总额（亿元）
  - `rz_che` (number)：融资偿还额：当日还掉的融资额（亿元）
  - `rq_mcl` (number)：融券卖出量：当日融券卖出成交的股数（亿股）
  - `rq_yl` (number)：融券余量：截至当日收盘未偿还的融券股数（亿股）
  - `rq_che` (number)：融券偿还量：当日还掉的融券股数（亿股）
  - `rq_ye` (number)：融券余额：融券余量按当日收盘价折算的金额（亿元）
  - `rzrq_ye` (number)：融资融券余额：融资余额 + 融券余额（亿元）

### 深交所两融数据 — `get_ch_szse_market_margin`
分类：特色数据

  - `market` (string)：市场代码（SSE 上交所 / SZSE 深交所）
  - `date` (string)：交易日期
  - `rz_mre` (number)：融资买入额：当日融资买入成交的金额（亿元）
  - `rz_ye` (number)：融资余额：截至当日收盘未偿还的融资负债总额（亿元）
  - `rz_che` (number)：融资偿还额：当日还掉的融资额（亿元）
  - `rq_mcl` (number)：融券卖出量：当日融券卖出成交的股数（亿股）
  - `rq_yl` (number)：融券余量：截至当日收盘未偿还的融券股数（亿股）
  - `rq_che` (number)：融券偿还量：当日还掉的融券股数（亿股）
  - `rq_ye` (number)：融券余额：融券余量按当日收盘价折算的金额（亿元）
  - `rzrq_ye` (number)：融资融券余额：融资余额 + 融券余额（亿元）

### 个股主买净额(实时) — `get_ch_stock_force_net_real`
分类：特色数据

  - `date` (string)：交易日期（YYYY-MM-DD）
  - `date_int` (integer)：交易日期（YYYYMMDD）
  - `buy` (number)：主动买额（元）
  - `sell` (number)：主动卖额（元）
  - `net` (number)：主买净额 = buy − sell（元）

### 个股主买净额(历史) — `get_ch_stock_force_net_history`
分类：特色数据

  - `date` (string)：交易日期（YYYY-MM-DD）
  - `buy` (number)：主动买额（元）
  - `sell` (number)：主动卖额（元）
  - `net` (number)：主买净额 = buy − sell（元）

### 订阅港股实时行情通道 — `subscribe_hk_stock_real`
分类：港股行情

  - `code` (string)：代码（指数如 HSI.QQZS，个股如 02942.HK）
  - `latest` (number)：最新价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `low` (number)：今日最低价
  - `volume` (number)：成交量(手)
  - `turnover` (number)：成交额
  - `prev_close` (number)：昨收

### 获取港股实时行情 — `get_hk_stock_real`
分类：港股行情

  - `code` (string)：代码（指数如 HSI.QQZS，个股如 02942.HK）
  - `latest` (number)：最新价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `low` (number)：今日最低价
  - `volume` (number)：成交量(手)
  - `turnover` (number)：成交额
  - `prev_close` (number)：昨收

### 订阅港股指数实时行情通道 — `subscribe_hk_market_real`
分类：港股行情

  - `code` (string)：代码（指数如 HSI.QQZS，个股如 02942.HK）
  - `latest` (number)：最新价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `low` (number)：今日最低价
  - `volume` (number)：成交量
  - `turnover` (number)：成交额
  - `prev_close` (number)：昨收

### 获取港股指数实时行情 — `get_hk_market_real`
分类：港股行情

  - `code` (string)：代码（指数如 HSI.QQZS，个股如 02942.HK）
  - `latest` (number)：最新价
  - `open` (number)：今日开盘价
  - `high` (number)：今日最高价
  - `low` (number)：今日最低价
  - `volume` (number)：成交量
  - `turnover` (number)：成交额
  - `prev_close` (number)：昨收

### 港股股票列表 — `get_hk_stock`
分类：港股行情

  - `name` (string)：
  - `code` (string)：个股代码
  - `total_shares` (number)：总股本(股)
  - `time_to_market` (string)：上市日期

### 港股个股历史日线 — `get_hk_stock_day_history`
分类：港股行情

  - `close` (number)：
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期

### 港股个股历史周线 — `get_hk_stock_week_history`
分类：港股行情

  - `close` (number)：
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期
  - `trading_days` (integer)：周内交易天数

### 港股个股历史月线 — `get_hk_stock_month_history`
分类：港股行情

  - `close` (number)：
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期
  - `trading_days` (integer)：周内交易天数

### 港股指数历史日线 — `get_hk_market_history`
分类：港股行情

  - `close` (number)：
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期

### 港股指数历史周线 — `get_hk_market_week_history`
分类：港股行情

  - `close` (number)：
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期
  - `trading_days` (integer)：周内交易天数

### 港股指数历史月线 — `get_hk_market_month_history`
分类：港股行情

  - `close` (number)：
  - `open` (number)：开盘价
  - `high` (number)：最高价
  - `low` (number)：最低价
  - `last_close` (number)：昨收价
  - `volume` (number)：成交量(股)
  - `amount` (number)：成交额(万元)
  - `date` (string)：日期
  - `trading_days` (integer)：周内交易天数

### 港股主要财务指标 — `get_hk_stock_main_fin_data`
分类：港股行情

  - `basic_eps` (number)：
  - `diluted_eps` (number)：稀释每股收益(元)
  - `ttm_eps` (number)：TTM每股收益(元)
  - `bvps` (number)：每股净资产(元)
  - `ops_cash_per_share` (number)：每股经营现金流(元)
  - `ops_rev_per_share` (number)：每股营业收入(元)
  - `total_revenue` (number)：营业总收入(元)
  - `revenue_yoy` (number)：营业总收入同比增长(%)
  - `revenue_qoq` (number)：营业总收入滚动环比增长(%)
  - `gross_profit` (number)：毛利润(元)
  - `gp_yoy` (number)：毛利润同比增长(%)
  - `gp_qoq` (number)：
  - `net_profit` (number)：
  - `np_yoy` (number)：
  - `np_qoq` (number)：
  - `tax_to_profit` (number)：
  - `ops_cf_to_rev` (number)：
  - `avg_roe` (number)：
  - `ann_roe` (number)：
  - `roa` (number)：
  - `gross_margin` (number)：
  - `net_margin` (number)：
  - `ann_roi` (number)：
  - `ar_turnover` (number)：
  - `inv_turnover` (number)：
  - `ca_turnover` (number)：
  - `ta_turnover` (number)：
  - `current_ratio` (number)：
  - `curr_liab_ratio` (number)：
  - `debt_ratio` (number)：
  - `equity_multi` (number)：
  - `equity_ratio` (number)：
  - `tag_date` (string)：
  - `report_type` (string)：

### 港股资产负债表 — `get_hk_stock_balance_sheet`
分类：港股行情

  - `property_plant_equipment` (number)：
  - `investment_property` (number)：投资物业
  - `intangible_assets` (number)：无形资产
  - `land_use_rights` (number)：土地使用权
  - `construction_in_progress` (number)：在建工程
  - `deferred_tax_assets` (number)：递延所得税资产
  - `prepayments_other_assets` (number)：预付款项、按金及其他资产
  - `investment_in_associates` (number)：于联营公司的投资
  - `investment_in_joint_ventures` (number)：于合营公司的投资
  - `fvtpl_financial_assets` (number)：指定以公允价值记账之金融资产
  - `time_deposits` (number)：定期存款
  - `other_financial_assets` (number)：
  - `non_current_assets_total` (number)：
  - `inventory` (number)：
  - `accounts_receivable` (number)：
  - `current_prepayments_other` (number)：
  - `restricted_cash` (number)：
  - `cash_cash_equivalents` (number)：
  - `current_time_deposits` (number)：
  - `current_fvtpl_financial_assets` (number)：
  - `current_other_financial_assets` (number)：
  - `current_assets_total` (number)：
  - `total_assets` (number)：
  - `accounts_payable` (number)：
  - `notes_payable` (number)：
  - `taxes_payable` (number)：
  - `lease_liabilities` (number)：
  - `deferred_revenue` (number)：
  - `other_payables_accruals` (number)：
  - `current_borrowings` (number)：
  - `other_financial_liabilities` (number)：
  - `current_liabilities_total` (number)：
  - `non_current_borrowings` (number)：
  - `deferred_tax_liabilities` (number)：
  - `non_current_lease_liabilities` (number)：
  - `non_current_deferred_revenue` (number)：
  - `long_term_payables` (number)：
  - `non_current_notes_payable` (number)：
  - `non_current_other_financial_liabilities` (number)：
  - `non_current_liabilities_total` (number)：
  - `total_liabilities` (number)：
  - `non_controlling_interests` (number)：
  - `net_assets` (number)：
  - `share_premium` (number)：
  - `retained_earnings` (number)：
  - `other_reserves` (number)：
  - `treasury_shares` (number)：
  - `equity_attributable_owners` (number)：
  - `total_equity` (number)：
  - `total_equity_non_current_liabilities` (number)：

### 港股利润表 — `get_hk_stock_profit_statement`
分类：港股行情

  - `report_date` (string)：
  - `report_type` (string)：报告类型
  - `turnover` (number)：营业额
  - `other_revenue` (number)：其他收入
  - `total_revenue` (number)：总收入
  - `cost_of_revenue` (number)：收入成本
  - `gross_profit` (number)：毛利
  - `other_income_loss_net` (number)：其他收益/(亏损)净额
  - `sales_marketing_expenses` (number)：销售及市场推广开支
  - `general_admin_expenses` (number)：一般及行政开支
  - `operating_profit` (number)：经营盈利
  - `interest_income` (number)：
  - `finance_costs` (number)：
  - `share_of_associates_jv_profit_loss` (number)：
  - `investment_income_loss_net` (number)：
  - `profit_before_tax` (number)：
  - `income_tax_expense` (number)：
  - `profit_after_tax_continuing` (number)：
  - `profit_after_tax` (number)：
  - `non_controlling_interests` (number)：
  - `profit_attributable_owners` (number)：
  - `basic_eps` (number)：
  - `diluted_eps` (number)：
  - `other_comprehensive_income` (number)：
  - `total_comprehensive_income` (number)：
  - `comprehensive_income_nci` (number)：
  - `comprehensive_income_owners` (number)：
  - `currency` (string)：

### 港股现金流表 — `get_hk_stock_cash_flow`
分类：港股行情

  - `report_date` (string)：
  - `report_type` (string)：报告类型
  - `profit_before_tax_subtotal` (number)：除税前溢利小计
  - `interest_income` (number)：利息收入
  - `interest_and_related_expenses` (number)：利息及相关开支
  - `dividend_income` (number)：股息收入
  - `share_of_associates_jv_profit_loss` (number)：分占联营公司及合营公司的(盈利)/亏损净额
  - `impairment_loss` (number)：无形资产、土地使用权、使用权资产、投资物业以及物业、设备及器材的减值净额
  - `fv_gain_loss` (number)：以公允价值计量且其变动计入损益的金融资产及其他金融工具的公允价值收益净额
  - `gain_on_disposal_of_assets` (number)：减:出售资产之溢利
  - `depreciation_amortization` (number)：加:折旧及摊销
  - `exchange_loss_gain` (number)：
  - `operating_adjustment_other` (number)：
  - `operating_profit_before_wc` (number)：
  - `inventory_change` (number)：
  - `accounts_receivable_change` (number)：
  - `accounts_payable_change` (number)：
  - `other_tax_liabilities_change` (number)：
  - `prepayments_other_assets_change` (number)：
  - `other_payables_accruals_change` (number)：
  - `deferred_revenue_change` (number)：
  - `cash_from_operating_activities` (number)：
  - `income_tax_paid` (number)：
  - `net_cash_from_operating_activities` (number)：
  - `interest_received_investing` (number)：
  - `dividends_received_investing` (number)：
  - `deposits_change` (number)：
  - `disposal_of_ppe` (number)：
  - `purchase_of_intangible_assets` (number)：
  - `disposal_of_subsidiaries` (number)：
  - `acquisition_of_subsidiaries` (number)：
  - `cash_from_investment_recovery` (number)：
  - `cash_paid_for_investment` (number)：
  - `investing_other_items` (number)：
  - `net_cash_used_in_investing_activities` (number)：
  - `cash_before_financing` (number)：
  - `new_borrowings` (number)：
  - `repayment_of_borrowings` (number)：
  - `interest_paid_financing` (number)：
  - `dividends_paid_financing` (number)：
  - `issue_of_shares` (number)：
  - `share_repurchase` (number)：
  - `repayment_of_notes_payable` (number)：
  - `proceeds_from_notes_payable` (number)：
  - `lease_principal_payments` (number)：
  - `purchase_minority_interest` (number)：
  - `share_options_tax_payment` (number)：
  - `net_cash_used_in_financing_activities` (number)：
  - `net_increase_decrease_cash` (number)：
  - `opening_cash_equivalents` (number)：

### 获取美股指数实时行情 — `get_us_market_real`
分类：美股行情

  - （该接口无结构化返回字段定义）

### 获取美股个股实时行情 — `get_us_stock_real`
分类：美股行情

  - （该接口无结构化返回字段定义）

### 订阅美股指数实时行情通道 — `subscribe_us_market_real`
分类：美股行情

  - （该接口无结构化返回字段定义）

### 订阅美股个股实时行情通道 — `subscribe_us_stock_real`
分类：美股行情

  - （该接口无结构化返回字段定义）

### 概念板块列表 — `get_ch_concept_classified_source_d`
分类：数据源D

  - `code` (string)：板块代码（如 90.BK0425）
  - `name` (string)：板块名称
  - `profile` (string)：板块简介
  - `start_date` (string)：起始日期
  - `update_date` (string)：更新日期
  - `constituent_count` (integer)：成分股数量
  - `constituents` (array<string>)：成分股代码列表

### 概念板块实时行情 — `get_ch_concept_real_source_d`
分类：数据源D

  - `price` (number)：现价/最新价（元）
  - `prev_close` (number)：昨收价（元）
  - `high` (number)：当日最高价（元）
  - `low` (number)：当日最低价（元）
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（元）

### 概念板块日线 — `get_ch_concept_day_k_source_d`
分类：数据源D

  - `date` (string)：交易日期（YYYY-MM-DD）
  - `open` (number)：开盘价（元）
  - `high` (number)：最高价（元）
  - `low` (number)：最低价（元）
  - `close` (number)：收盘价（元）
  - `prev_close` (number)：昨收（元）
  - `volume` (number)：成交量（手）
  - `volume_share` (number)：成交量（股）
  - `amount` (number)：成交额（元）

### 行业板块列表 — `get_ch_industry_classified_source_d`
分类：数据源D

  - `code` (string)：板块代码（如 90.BK0420）
  - `name` (string)：板块名称
  - `profile` (string)：板块简介（当前为空）
  - `start_date` (string)：起始日期
  - `update_date` (string)：更新日期
  - `constituent_count` (integer)：成分股数量
  - `constituents` (array<string>)：成分股代码列表

### 行业板块实时行情 — `get_ch_industry_real_source_d`
分类：数据源D

  - `price` (number)：现价/最新价（元）
  - `prev_close` (number)：昨收价（元）
  - `high` (number)：当日最高价（元）
  - `low` (number)：当日最低价（元）
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（元）

### 行业板块日线 — `get_ch_industry_day_k_source_d`
分类：数据源D

  - `date` (string)：交易日期（YYYY-MM-DD）
  - `open` (number)：开盘价（元）
  - `high` (number)：最高价（元）
  - `low` (number)：最低价（元）
  - `close` (number)：收盘价（元）
  - `prev_close` (number)：昨收（元）
  - `volume` (number)：成交量（手）
  - `volume_share` (number)：成交量（股）
  - `amount` (number)：成交额（元）

### 地域板块列表 — `get_ch_region_classified_source_d`
分类：数据源D

  - `code` (string)：板块代码
  - `name` (string)：板块名称
  - `profile` (string)：板块简介（可能为空）
  - `start_date` (string)：起始日期
  - `update_date` (string)：更新日期
  - `constituent_count` (integer)：成分股数量
  - `constituents` (array<string>)：成分股代码列表

### 地域板块实时行情 — `get_ch_region_real_source_d`
分类：数据源D

  - `price` (number)：现价/最新价（元）
  - `prev_close` (number)：昨收价（元）
  - `high` (number)：当日最高价（元）
  - `low` (number)：当日最低价（元）
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（元）

### 地域板块日线 — `get_ch_region_day_k_source_d`
分类：数据源D

  - `date` (string)：交易日期（YYYY-MM-DD）
  - `open` (number)：开盘价（元）
  - `high` (number)：最高价（元）
  - `low` (number)：最低价（元）
  - `close` (number)：收盘价（元）
  - `prev_close` (number)：昨收（元）
  - `volume` (number)：成交量（手）
  - `volume_share` (number)：成交量（股）
  - `amount` (number)：成交额（元）

### 主题板块列表 — `get_ch_strategy_classified_source_d`
分类：数据源D

  - `code` (string)：板块代码
  - `name` (string)：板块名称
  - `profile` (string)：板块简介（可能为空）
  - `start_date` (string)：起始日期
  - `update_date` (string)：更新日期
  - `constituent_count` (integer)：成分股数量
  - `constituents` (array<string>)：成分股代码列表

### 主题板块实时行情 — `get_ch_strategy_real_source_d`
分类：数据源D

  - `price` (number)：现价/最新价（元）
  - `prev_close` (number)：昨收价（元）
  - `high` (number)：当日最高价（元）
  - `low` (number)：当日最低价（元）
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（元）

### 主题板块日线 — `get_ch_strategy_day_k_source_d`
分类：数据源D

  - `date` (string)：交易日期（YYYY-MM-DD）
  - `open` (number)：开盘价（元）
  - `high` (number)：最高价（元）
  - `low` (number)：最低价（元）
  - `close` (number)：收盘价（元）
  - `prev_close` (number)：昨收（元）
  - `volume` (number)：成交量（手）
  - `volume_share` (number)：成交量（股）
  - `amount` (number)：成交额（元）

### 订阅概念板块实时行情(数据源D) — `subscribe_ch_concept_real_source_d`
分类：数据源D

  - `price` (number)：现价/最新价（元）
  - `prev_close` (number)：昨收价（元）
  - `high` (number)：当日最高价（元）
  - `low` (number)：当日最低价（元）
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（元）

### 订阅行业板块实时行情(数据源D) — `subscribe_ch_industry_real_source_d`
分类：数据源D

  - `price` (number)：现价/最新价（元）
  - `prev_close` (number)：昨收价（元）
  - `high` (number)：当日最高价（元）
  - `low` (number)：当日最低价（元）
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（元）

### 订阅地域板块实时行情(数据源D) — `subscribe_ch_region_real_source_d`
分类：数据源D

  - `price` (number)：现价/最新价（元）
  - `prev_close` (number)：昨收价（元）
  - `high` (number)：当日最高价（元）
  - `low` (number)：当日最低价（元）
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（元）

### 订阅主题板块实时行情(数据源D) — `subscribe_ch_strategy_real_source_d`
分类：数据源D

  - `price` (number)：现价/最新价（元）
  - `prev_close` (number)：昨收价（元）
  - `high` (number)：当日最高价（元）
  - `low` (number)：当日最低价（元）
  - `volume` (number)：成交量（手）
  - `amount` (number)：成交额（元）

