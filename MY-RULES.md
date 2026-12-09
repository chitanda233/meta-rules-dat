# 我的自定义规则

这里是本仓库自定义规则的固定入口。日常查看和管理请从默认分支 `master` 打开本文件。

## 规则文件

- [强制直连规则 JSON](my-rules/myself-direct.json)
- [强制直连规则 SRS（二进制）](my-rules/myself-direct.srs)
- [代理规则 JSON](my-rules/myself-proxy.json)
- [代理规则 SRS（二进制）](my-rules/myself-proxy.srs)
- [富途规则 JSON](my-rules/futu.json)
- [富途规则 SRS（二进制）](my-rules/futu.srs)
- [券商规则 JSON](my-rules/broker.json)
- [券商规则 SRS（二进制）](my-rules/broker.srs)
- [银行规则 JSON](my-rules/bank.json)
- [银行规则 SRS（二进制）](my-rules/bank.srs)
- [苹果服务规则 JSON](my-rules/apple.json)
- [苹果服务规则 SRS（二进制）](my-rules/apple.srs)
- [PayPal 规则 JSON](my-rules/paypal.json)
- [PayPal 规则 SRS（二进制）](my-rules/paypal.srs)

## 维护说明

`my-rules/` 是自定义规则的唯一维护入口。`sing` 分支已停止维护，请将旧订阅地址迁移至 `master/my-rules/` 下的对应文件。修改 JSON 后，使用 `sing-box rule-set compile` 重新生成对应 SRS，确保两种格式一致。

券商与银行清单各自独立，来源和许可见 [my-rules 说明](my-rules/README.md#券商与银行清单)。

富途规则合并了上游的 Futu 域名集和 Karing「富途」分组中新增的 `futu.com` 与 IP 网段。[上游规则快照](https://github.com/MetaCubeX/meta-rules-dat/blob/12f5451acf88c4b7e49ec0cca0b20f9cde36bfa7/geo/geosite/futu.json)

修改 `futu.json` 后，在仓库根目录运行 `sing-box rule-set compile --output my-rules/futu.srs my-rules/futu.json` 重新生成 SRS。
