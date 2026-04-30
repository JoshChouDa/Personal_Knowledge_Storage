# DWC PCIe Dual Mode Controller Databook

## 一句话总结
Synopsys DesignWare Cores PCIe Dual Mode Controller 的完整技术参考手册（v6.00a），涵盖架构设计、控制器操作、信号接口和寄存器编程，是 PCIe IP 集成和驱动开发的核心工程文档。

## 标签
#pcie/databook #pcie/controller #hardware/ip #synopsys/dwc

## 来源
- URL: 本地文档（Synopsys SolvNetPlus 获取）
- 日期: 2022-06
- 版本: 6.00a
- 页数: 888
- 厂商: Synopsys, Inc.

## 笔记

### 文档结构速查

| 章节 | 页码 | 内容 |
|------|------|------|
| **Ch.1 Product Overview** | p29 | 产品概述、应用场景、特性限制、频率/速率/位宽支持、Controller-PHY 兼容性、交付物 |
| **Ch.2 Architecture** | p55 | 控制器架构、RAM 需求（ECC 保护）、时钟系统（含 Frequency Step Module）、复位机制、接收队列结构 |
| **Ch.3 Controller Operations** | p111 | 核心操作：初始化、链路建立、TLP 收发处理、寄存器模块（LBC/DBI）、RAS、消息/中断、流控、iATU、电源管理、SR-IOV 等 |
| **Ch.4 Signal Interfaces** | p427 | XALI 发送/接收接口、AXI Bridge、DMA、HDMA、调试接口 |
| **Ch.5+ 后续** | — | 寄存器详细定义、编程指南、时序图等 |

### 核心知识点

#### 控制器架构 (Ch.2)
- **RAM 需求**：Receive Buffer、Retry Buffer、FC Buffer 等，支持 External RAM Verilog instances 和 ECC 保护
- **时钟体系**：
  - `core_clk`（控制器主时钟）、`aux_clk`（辅助时钟）、AXI Bridge 独立时钟
  - Gen2-5 支持 `CX_FREQ_STEP_EN=1` 动态变速（Frequency Step Module），避免传统 speed change 的长延迟
  - 可移除参考时钟（SRIS/SRNS 场景）
- **复位**：PERST#、Hot Reset、FLR 等，需遵循上电时序

#### 控制器操作要点 (Ch.3)

| 模块 | 关键点 |
|------|--------|
| **初始化** | Bus/Device Number 分配、Segment ID、Link Training |
| **TLP 发送** | Gen6 Multistream 仲裁、Non-Flit 模式 ACK/NAK 调度、Replay Buffer |
| **TLP 接收** | Filtering（地址匹配）、Routing（RC/EP 不同）、Error Handling |
| **寄存器访问** | LBC (Local Bus Controller) 用于内部寄存器、DBI (Data Bus Interface) 用于 PCIe 配置空间、ECAM 访问 |
| **iATU** | 内部地址转换单元 — Outbound（CPU→PCIe）和 Inbound（PCIe→CPU）地址映射 |
| **RAS** | ECRC 线保护、RAS DP（Data Protection）、DES（Debug/Error Injection/Statistics） |
| **中断** | MSI/MSI-X 生成（USP）和接收（DSP）、INTx 传统中断 |
| **电源管理** | L0s/L1/L1 Substate/L0p/L2/L3、DPA（动态功耗分配）、Emergency Power Reduction |
| **SR-IOV** | 可编程 VF 分配、Extensible IOV、ARI 支持 |
| **流控** | Scaled Flow Control（Flit 模式下的共享信用） |
| **FLR** | Function Level Reset 及对 DMA/HDMA/AXI Bridge 的影响 |

#### Flit Mode 相关 (PCIe 6.0)
- Ch.1.3.1 提到 Gen6 Multistream Architecture
- Flit 模式下的 Scaled Flow Control 和 Shared Credits (Ch.3.10)
- Flit Performance Measurement Extended Capability (Ch.3.37)

### 与 PCIe Base Spec 的对应关系

| 协议概念 | Base Spec | DWC Databook 实现 |
|----------|-----------|-------------------|
| TLP 格式 | Ch.2 | Ch.3.3-3.5（TX/RX TLP Processing + OHC） |
| 配置空间 | Ch.6 | Ch.3.6（LBC + DBI 访问） |
| 电源管理 | Ch.7 | Ch.3.18 |
| 错误处理 (AER) | Ch.8 | Ch.3.7（RAS） |
| SR-IOV | Ch.9 | Ch.3.20 |
| MSI/MSI-X | 后续章节 | Ch.3.9 [[msi-msix]] |

## 与我相关
- PCIe Agent 开发需要理解 DWC 控制器的寄存器接口（DBI/LBC），重点看 Ch.3.6
- TLP 收发处理流程（Ch.3.3-3.4）是调试链路层问题的关键
- iATU（Ch.3.12）是地址映射的核心，驱动开发必须掌握
- RAS DES（Ch.3.7.3）的错误注入功能可用于测试

## 待验证
- Ch.4 Signal Interfaces 的具体页码及子章节需补充
- Gen6 Multistream 模式的具体实现细节（文档为 6.00a 版本，可能仍在演进）
- AXI Bridge（Ch.4）与 Native PCIe 模式的差异

### 按章节拆分的笔记（1 章 = 1 篇）

| 章节 | 笔记 | 协议对应 |
|------|------|---------|
| Ch.1 Product Overview | [[dwc-ch1-overview]] | [[pcie-spec-ch1-intro]] |
| Ch.2 Architecture | [[dwc-ch2-architecture]] | [[pcie-spec-ch4-phy-logical]] |
| Ch.3 Controller Operations | [[dwc-ch3-operations]] | [[pcie-spec-ch2-tlp]] 等多章 |
| Ch.4 Signal Interfaces | [[dwc-ch4-signals]] | [[pcie-spec-ch7-init-config]] |
| Ch.5 AMBA | [[dwc-ch5-amba]] | — |
| Ch.6 Legacy DMA | [[dwc-ch6-legacy-dma]] | — |
| Ch.7 HDMA | [[dwc-ch7-hdma]] | — |
| Ch.8 CCIX | [[dwc-ch8-ccix]] | — |
| Ch.9 USB4 | [[dwc-ch9-usb4]] | — |
| Ch.10 IDE | [[dwc-ch10-ide]] | [[pcie-spec-ch2-tlp]] |
| Ch.11 Automotive | [[dwc-ch11-automotive]] | — |
| Ch.12 Embedded EP | [[dwc-ch12-embedded-ep]] | [[pcie-spec-ch1-intro]] |
| Ch.13 Parameters | [[dwc-ch13-parameters]] | — |

理解型笔记：[[msi-msix]]（MSI/MSI-X — 串联协议 Ch.6.1.4+Ch.7.7 + DWC Ch.3.9+Ch.4.10-11）

## 相关笔记
- [[pcie-base-spec-6.0.1]] — PCIe 6.0.1 协议规范，本 Databook 是其 DWC 实现
