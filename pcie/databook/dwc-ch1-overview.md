# DWC Databook Ch.1 — Product Overview（p29-54）

## 一句话总结
DWC PCIe DM Controller 产品概述：支持 EP/RC/Dual Mode，覆盖 Gen2 ~ Gen6（含 Gen6 Multistream 新架构），描述各速率/位宽组合、Controller-PHY 兼容性矩阵和 IP 交付物（coreConsultant、验证环境）。

## 标签
#pcie/databook #pcie/dwc-ch1

## 来源
- 文档: [[dwc-pcie-ctl-dm-databook]] Ch.1, p29-54
- 版本: 6.00a, June 2022

## 笔记

### 章节结构

| 小节 | 页码 | 内容 |
|------|------|------|
| 1.1 General Product Description | p30 | 产品定位、关键特性摘要 |
| 1.2 Applications | p32 | 典型应用场景 |
| 1.3 Features & Limitations | p33 | Gen6 Multistream 架构 vs Gen5 及以下模式 |
| 1.4 Frequency, Speed, Width | p37 | 各速率/位宽/频率组合、Controller-PHY 兼容性矩阵 |
| 1.5 Deliverables | p52 | coreConsultant、验证环境、Synopsys 工具链 |
| 1.6 Standards | p54 | 遵循的协议版本 |

### Gen6 Multistream Architecture（Ch.1.3.1, p33）

- Flit Mode 不再是单一线程的 TLP 处理
- **Multistream**：多个独立的逻辑流共享一个物理链路
- 每个 Stream 有独立的信用、排序域和重传
- 这是 DWC 6.00a 最核心的新特性

### Controller-PHY 兼容性（Ch.1.4.4, p45）

DWC Controller 不直接包含 SerDes PHY——它通过 XALI 标准接口与外部 PHY IP 连接。兼容性矩阵定义了：
- 每种速率下哪款 Synopsys PHY 可以配对
- PIPE 接口模式
- 速率/位宽组合的限制

### 跨文档桥接

- DWC 产品定位 → Spec [[pcie-spec-ch1-intro]] 的拓扑定义（EP/RC/Switch）
- Gen6 Multistream → Spec [[pcie-spec-ch2-tlp]] 的 Flit Mode 定义（Flit 内部可混装多 Stream TLP）
- Controller-PHY 兼容性 → Spec [[pcie-spec-ch8-electrical]] 定义电气规范，PHY 负责满足

## 相关笔记
- [[dwc-pcie-ctl-dm-databook]] — Databook 总索引
- [[dwc-ch2-architecture]] — 控制器架构
- [[pcie-spec-ch1-intro]] — 协议拓扑和分层模型
