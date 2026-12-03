# 自定义规则

本目录集中存放个人自定义规则，位于仓库默认分支 `master`，方便直接查找。

| 用途 | JSON | SRS |
|---|---|---|
| 强制直连 | [myself-direct.json](myself-direct.json) | [myself-direct.srs](myself-direct.srs) |
| 代理 | [myself-proxy.json](myself-proxy.json) | [myself-proxy.srs](myself-proxy.srs) |
| 富途 | [futu.json](futu.json) | [futu.srs](futu.srs) |

本目录是自定义规则的唯一维护入口。`sing` 分支已停止维护，请使用本目录中的 JSON 或 SRS 订阅地址。修改 JSON 后需重新编译对应 SRS。
