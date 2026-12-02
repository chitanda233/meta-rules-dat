# 自定义规则

本目录集中存放个人自定义规则，位于仓库默认分支 `master`，方便直接查找。

| 用途 | JSON | SRS |
|---|---|---|
| 强制直连 | [myself-direct.json](myself-direct.json) | [myself-direct.srs](myself-direct.srs) |
| 代理 | [myself-proxy.json](myself-proxy.json) | [myself-proxy.srs](myself-proxy.srs) |
| 富途 | [futu.json](futu.json) | [futu.srs](futu.srs) |
| google-fish | [google-fish.json](google-fish.json) | [google-fish.srs](google-fish.srs) |

`myself-direct` 和 `myself-proxy` 在 `sing` 分支的 `geo/geosite/` 目录仍保留运行时兼容副本。修改这两组规则时需要同步维护两处文件。
