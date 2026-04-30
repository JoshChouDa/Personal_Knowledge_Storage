# DWC Databook Ch.3 — Controller Operations（p111-426）

## 一句话总结
这一章是 DWC 的"实战手册"——从初始化到建链，从 TLP 收发到中断生成，从寄存器访问到电源管理，所有控制器的运行时操作都在这章。也是 DWC Databook 最大的一章，和 Spec Ch.2/3/6/7 的关系最密切。

## 标签
#pcie/databook #pcie/dwc-ch3

## 来源
- 文档: [[dwc-pcie-ctl-dm-databook]] Ch.3, p111-426
- 版本: 6.00a, June 2022

## 笔记

### 章节结构（38 个子模块）

| 小节 | 页码 | 内容 | 对应 Spec |
|------|------|------|-----------|
| 3.1 Initialization | p113 | Bus/Device Number, Segment ID | [[pcie-spec-ch1-intro]] 拓扑 |
| 3.2 Link Establishment | p121 | Lane Resizing, Reversal, Flipping | [[pcie-spec-ch4-phy-logical]] LTSSM |
| 3.3 Transmit TLP Processing | p126 | TX 仲裁（Gen6 Multistream）、ACK/NAK 调度、Replay | [[pcie-spec-ch2-tlp]] + [[pcie-spec-ch3-dll]] |
| 3.4 Receive TLP Processing | p140 | 收包过滤、路由、错误处理 | [[pcie-spec-ch2-tlp]] |
| 3.5 TLP OHC | p146 | Flit Mode Orthogonal Header Content | [[pcie-spec-ch2-tlp]] Ch.2.2.11 |
| 3.6 Register Module, LBC, DBI | p149 | 配置空间访问三种接口 | [[pcie-spec-ch7-init-config]] |
| 3.7 RAS | p196 | ECRC/Data Protection/DES | [[pcie-spec-ch6-system]] |
| 3.8 Messages | p227 | 消息生成和接收 | [[pcie-spec-ch2-tlp]] Message |
| 3.9 Interrupts | p249 | MSI/MSI-X 生成 (USP) 和接收 (DSP) | [[pcie-spec-ch6-system]] Ch.6.1.4 + [[msi-msix]] |
| 3.10 Flow Control | p262 | Scaled FC + Shared Credits (Flit) | [[pcie-spec-ch3-dll]] Ch.3.4 |
| 3.11 Retry Mechanism | p265 | TX 重传硬件逻辑 | [[pcie-spec-ch3-dll]] Ch.3.6 |
| 3.12 iATU | p266 | Outbound/Inbound 地址转换 | —（纯硬件实现） |
| 3.13 ATS | p298 | Address Translation Services | [[pcie-spec-ch10-ats]] |
| 3.14 PRS | p300 | Page Request Services | [[pcie-spec-ch9-sriov]] |
| 3.15 PASID | p301 | Process Address Space ID | [[pcie-spec-ch9-sriov]] |
| 3.16 P2P | p302 | Peer-to-Peer 支持 | — |
| 3.17 Speed Modes | p303 | Gen2-5 各代操作 | [[pcie-spec-ch4-phy-logical]] |
| 3.18 Power Management | p310 | L0s/L1/L1 Subs/L0p/L2/L3/DPA/Domain Gating | [[pcie-spec-ch5-power]] |
| 3.19 ARI | p368 | Alternative Routing-ID | [[pcie-spec-ch9-sriov]] Ch.9.4 |
| 3.20 SR-IOV | p369 | 可编程 VF、Extensible IOV | [[pcie-spec-ch9-sriov]] |
| 3.21 FLR | p375 | Function Level Reset 对 DMA/HDMA/AXI 的影响 | [[pcie-spec-ch6-system]] |
| 3.22 Completion Timeout | p379 | 完成包超时范围 | [[pcie-spec-ch2-tlp]] Ch.2.8 |
| 3.23 Crosslink | p380 | 交叉连接 | — |
| 3.24 TPH | p381 | TLP Processing Hints | — |
| 3.25 AtomicOps | p383 | 原子操作（AXI5 支持） | — |
| 3.26 TLP Prefix | p387 | TLP 前缀 | [[pcie-spec-ch2-tlp]] Ch.2.2.10 |
| 3.27 SRIS | p390 | Separate Refclk | [[pcie-spec-ch5-power]] |
| 3.28-3.38 | p391+ | RN, Expansion ROM, PTM, ACS, MCTP, DPC, DMWr, ECAM, NPEM, Flit Performance, Completion Queue |

### 跨文档桥接（按功能域）

**TLP 处理线：**
- DWC TX (Ch.3.3) + RX (Ch.3.4) → Spec [[pcie-spec-ch2-tlp]] TLP 格式 + [[pcie-spec-ch3-dll]] ACK/NAK

**寄存器访问线：**
- DWC LBC/DBI/PCIe Wire (Ch.3.6) → Spec [[pcie-spec-ch7-init-config]] 配置空间布局
- 三种访问接口的详细信号 → [[dwc-ch4-signals]] Ch.4.8-4.9

**中断线：**
- DWC 中断生成/接收 (Ch.3.9) → Spec [[pcie-spec-ch6-system]] Ch.6.1.4 MSI/MSI-X 操作模型 + [[pcie-spec-ch7-init-config]] Ch.7.7 Capability 结构
- 理解型笔记 [[msi-msix]] 串联三者

**电源管理线：**
- DWC PM (Ch.3.18) → Spec [[pcie-spec-ch5-power]] 各状态定义

**错误处理线：**
- DWC RAS (Ch.3.7) → Spec [[pcie-spec-ch6-system]] Ch.6.2 AER 系统行为

**虚拟化线：**
- DWC SR-IOV/ARI/ATS/PRS/PASID (Ch.3.13-3.15, 3.19-3.20) → Spec [[pcie-spec-ch9-sriov]] + [[pcie-spec-ch10-ats]]

## 相关笔记
- [[dwc-pcie-ctl-dm-databook]] — Databook 总索引
- [[dwc-ch2-architecture]] — 本章操作依赖的架构基础
- [[dwc-ch4-signals]] — 本章提到的信号接口章节
- [[pcie-spec-ch2-tlp]] — TLP 格式的协议定义
