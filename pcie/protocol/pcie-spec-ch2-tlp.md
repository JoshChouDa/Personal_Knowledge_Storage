# PCIe Spec Ch.2 — Transaction Layer（p123-276）

## 一句话总结
Transaction Layer 定义 TLP 包格式、四种事务类型（Memory/IO/Config/Message）、三种路由方式（地址/ID/隐式）和流控/排序/虚拟通道机制，是 PCIe 协议栈最核心的一层——后面的 DLL 和 PHY 只是把 TLP 可靠地传出去。

## 标签
#pcie/protocol #pcie/spec-ch2 #pcie/tlp

## 来源
- 文档: [[pcie-base-spec-6.0.1]] Ch.2, p123-276
- 日期: 2022-08-29

## 笔记

### 章节结构

| 小节 | 页码 | 内容 |
|------|------|------|
| 2.1 Transaction Layer Overview | p123 | 四种地址空间 & 事务类型 |
| 2.2 TLP Packet Definition | p127 | **核心章节** — Header 字段、Non-Flit/Flit Mode 两种格式、路由规则、各类请求/完成包 |
| 2.3 Handling of Received TLPs | p215 | 收包处理规则（Request → 响应、Completion → 匹配） |
| 2.4 Transaction Ordering | p233 | 事务排序模型、生产者-消费者语义 |
| 2.5 Virtual Channel (VC) | p240 | TC→VC 映射、独立流控 |
| 2.6 Ordering & Receive Buffer FC | p246 | 流控详细规则：PH/NPH/CplH/CplD 四类信用 |
| 2.7 End-to-End Data Integrity | p265 | ECRC 规则、Data Poisoning（EP bit） |
| 2.8 Completion Timeout | p272 | 请求超时机制 |
| 2.9 Link Status Dependencies | p273 | DL_Down/Up 时 Transaction Layer 的行为 |

### 核心概念

**四种 TLP 事务（Ch.2.1.1）：**

| 事务 | 路由 | 用途 | DWC 实现 |
|------|------|------|---------|
| Memory (MRd/MWr) | 地址路由 | 读写 MMIO / DMA | [[dwc-ch3-operations]] iATU 做地址转换 |
| I/O (IORd/IOWr) | 地址路由 | Legacy IO 端口（不推荐） | DWC 支持但少用 |
| Config (CfgRd/CfgWr) | ID 路由 | 枚举阶段发现设备 | [[dwc-ch4-signals]] DBI 接口处理 |
| Message (Msg/MsgD) | 隐式路由 | 中断/PM/错误信号 | [[dwc-ch3-operations]] Ch.3.8 消息生成/接收 |

**Non-Flit vs Flit Mode TLP Header（Ch.2.2.1）：**
- Non-Flit（Gen5 及以前）：3DW 或 4DW Header，可变长 TLP
- Flit Mode（Gen6）：定长 256B Flit，一个 Flit 可容纳多个 TLP；OHC（Orthogonal Header Content）抽取公共 Header 字段减少冗余

**路由（Ch.2.2.4）：**
- 地址路由：64-bit Address 匹配 BAR
- ID 路由：Bus(8) + Device(5) + Function(3)
- 隐式路由：Message Code 决定目标（RC 收某些 Message，其他丢弃）

**流控信用（Ch.2.6）：**
- PH（Posted Header）+ PD（Posted Data）
- NPH（Non-Posted Header）+ NPD
- CplH（Completion Header）+ CplD
- DWC 实现在 [[dwc-ch3-operations]] Ch.3.10

### 跨文档桥接

- **TLP 发送/接收**：协议 Ch.2 定义了 TLP 包格式 → DWC [[dwc-ch3-operations]] Ch.3.3-3.4 是硬件收发流水线
- **ECRC**：协议 Ch.2.7 定义端到端 CRC → DWC [[dwc-ch3-operations]] Ch.3.7.1 RAS Wire Protection 实现
- **Non-Flit/Flit**：协议定义了两种格式的区别 → DWC [[dwc-ch1-overview]] Ch.1.3.1 提到 Gen6 Multistream 架构是 Flit Mode 的硬件支撑
- **流控**：协议 Ch.2.6 定义信用模型 → DWC [[dwc-ch3-operations]] Ch.3.10 Scaled Flow Control 是 Flit Mode 的适配

## 相关笔记
- [[pcie-base-spec-6.0.1]] — 规范总索引
- [[pcie-spec-ch3-dll]] — DLL 层如何保证 TLP 可靠传输
- [[dwc-ch3-operations]] — DWC 的 TLP 收发硬件实现
