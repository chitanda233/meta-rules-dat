# 自定义规则

本目录集中存放个人自定义规则，位于仓库默认分支 `master`，方便直接查找。

| 用途 | JSON | SRS |
|---|---|---|
| 强制直连 | [myself-direct.json](myself-direct.json) | [myself-direct.srs](myself-direct.srs) |
| 代理 | [myself-proxy.json](myself-proxy.json) | [myself-proxy.srs](myself-proxy.srs) |
| 富途 | [futu.json](futu.json) | [futu.srs](futu.srs) |
| 券商 | [broker.json](broker.json) | [broker.srs](broker.srs) |
| 银行 | [bank.json](bank.json) | [bank.srs](bank.srs) |
| 苹果服务 | [apple.json](apple.json) | [apple.srs](apple.srs) |
| PayPal | [paypal.json](paypal.json) | [paypal.srs](paypal.srs) |

本目录是自定义规则的唯一维护入口。`sing` 分支已停止维护，请使用本目录中的 JSON 或 SRS 订阅地址。修改 JSON 后需重新编译对应 SRS。

## 券商与银行清单

2026-12-04 将 `forecho/broker-rules` 的 [Broker.list](https://github.com/forecho/broker-rules/blob/88f05d3e0141fbadc47663ccdd7a1efe67c0d83a/Broker.list) 和 [Bank.list](https://github.com/forecho/broker-rules/blob/88f05d3e0141fbadc47663ccdd7a1efe67c0d83a/Bank.list) 转为 sing-box v2 格式，保留精确域名、域名后缀及 IP 网段。

银行和券商的同步任务检查上游的 `main` 分支。`broker` 和 `bank` 的 JSON 及 SRS 由工作流生成。两份清单都完成转换和编译后才会发布更新，更新提交会记录对应的上游版本。

`broker` 与 `bank` 的 JSON 源文件及 SRS 按 [AGPL-3.0](LICENSE.forecho-broker-rules) 发布。上游注明券商清单最初来自 [Arthur-vx/broker-rules](https://github.com/Arthur-vx/broker-rules)，银行清单最初来自 [yeahwu/Rules-For-Quantumult-X](https://github.com/yeahwu/Rules-For-Quantumult-X/blob/368e8a6124f82d52f44df721b985f2f2e06fd0c3/Rules/Services/Bank.list)，相关 [MIT 许可](LICENSE.yeahwu-bank) 随附。

## 苹果服务

2026-12-06 导入 QuixoticHeart/rule-set 的 sing-box v2 苹果规则快照，保留上游的域名匹配条件和 IP 网段。 [上游快照](https://github.com/QuixoticHeart/rule-set/blob/389796bb041022024b0cb51a8136f748cd217f6d/singbox/version2/apple.json)

`apple.json` 与 `apple.srs` 随附上游 GPL-3.0 许可证。 [许可证](LICENSE.QuixoticHeart-rule-set)

## PayPal

2026-12-09 导入 MetaCubeX 的 sing-box v2 PayPal 完整规则快照，包含 `paypal.com`、`paypalobjects.com`、`paypal.me` 和 `paypal.com.cn`。 [导入来源](https://github.com/chitanda233/meta-rules-dat/blob/37e28ee096208e660339014d355fa5c2e8212f19/geo/geosite/paypal.json)

上游域名清单来自 v2fly/domain-list-community，随附 MIT 许可证。 [上游域名清单](https://github.com/v2fly/domain-list-community/blob/master/data/paypal) · [许可证](LICENSE.v2fly-domain-list-community)

## 上游规则自动同步

GitHub Actions 每天北京时间 12:07 计划运行一次，也可以手动运行。 [Sync rules from upstream](../.github/workflows/sync-upstream.yml)

这条工作流同步 MetaCubeX 的 `master`、`meta` 和 `release` 分支，也更新银行、券商、苹果和 PayPal 规则。分支同步会保留本仓库中上游已删除的文件。

- 苹果服务跟踪 `QuixoticHeart/rule-set` 的 `ruleset` 分支。 [sing-box v2 发布目录](https://github.com/QuixoticHeart/rule-set/tree/ruleset/singbox/version2)
- PayPal 跟踪 `MetaCubeX/meta-rules-dat` 的 `sing` 分支。 [PayPal 规则来源](https://github.com/MetaCubeX/meta-rules-dat/blob/sing/geo/geosite/paypal.json)

苹果和 PayPal 各自从同一上游提交下载 JSON 和 SRS，校验通过且文件有变化时成对更新。每个同步提交会记录上游版本。
