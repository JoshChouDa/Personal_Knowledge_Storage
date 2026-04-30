# PCI Express Base Specification 6.0.1

## 一句话总结
PCIe 6.0.1 官方基础规范（PCI-SIG 发布），定义 PCI Express 架构的三层模型（Transaction Layer / Data Link Layer / Physical Layer）、拓扑结构、配置机制、电源管理和错误处理，是理解现代 I/O 互连的核心参考文档。

## 标签
#hardware/pcie #protocol/specification #hardware/interconnect

## 来源
- URL: 本地文档（PCI-SIG 成员获取）
- 日期: 2022-08-29
- 版本: 6.0.1（Base 6.0 + Errata）
- 页数: 1927

## 笔记

### 文档结构速查（关键章节）

| 章节 | 页码 | 内容 |
|------|------|------|
| **Ch.1 Introduction** | p109 | PCIe 总线概览、链路、拓扑结构（RC/EP/Switch）、分层模型（三层 + 层间接口） |
| **Ch.2 Transaction Layer** | p123 | TLP 包格式定义（Non-Flit 模式 / Flit 模式）、路由寻址、Memory/IO/Config/Message 四种事务类型 |
| **Ch.3 Data Link Layer** | ~p195 | DLLP 包格式、ACK/NAK 协议、信用管理、电源管理链路状态 |
| **Ch.4 Physical Layer - Logical** | — | 8b/10b → 128b/130b → PAM-4 编码演进、加扰、链路训练与状态机 (LTSSM) |
| **Ch.5 Physical Layer - Electrical** | — | 电气规范、信号完整性、不同速率下的 TX/RX 参数 |
| **Ch.6 PCI Compatible Configuration** | — | 配置空间布局（Type 0/1 header）、Capability 链表、Extended Capability |
| **Ch.7 Power Management** | — | ASPM、设备电源状态 (D0-D3)、PME 消息 |
| **Ch.8 AER / Error Handling** | — | Advanced Error Reporting、错误分类（Correctable / Uncorrectable / Fatal） |
| **Ch.9 Virtualization** | — | SR-IOV、ARI、MR-IOV、Address Translation Services (ATS) |
| **Ch.10 Ordering** | — | PCI/PCIe 事务排序规则、Relaxed Ordering、ID-Based Ordering |
| **后续章节** | — | 中断 (MSI/MSI-X)、热插拔、安全 (IDE/DOE/CXL 相关)、合规性测试等 |

### 核心概念速查

- **分层模型**：Transaction Layer ↔ Data Link Layer ↔ Physical Layer，每层只与相邻层通过标准接口通信
- **Flit Mode**：PCIe 6.0 引入的 PAM-4 + Flit 模式，用定长 256B Flit 替代可变长 TLP 传输，前向纠错 (FEC) + CRC
- **Non-Flit Mode**：5.0 及之前版本的传统 TLP 传输方式
- **拓扑**：Root Complex → Switch → Endpoint（树形拓扑），RC 是 CPU/内存侧的根
- **四种事务**：Memory（读写）/ IO（legacy）/ Configuration（枚举设备）/ Message（中断、PM、错误等）
- **Routing**：地址路由（Memory/IO）、ID 路由（Config）、隐式路由（Message）

### PCIe 代际演进

| 版本 | 速率/ Lane | 编码 | 关键变化 |
|------|-----------|------|---------|
| 1.0/1.1 | 2.5 GT/s | 8b/10b | 初版 |
| 2.0/2.1 | 5.0 GT/s | 8b/10b | 速率翻倍 |
| 3.0/3.1 | 8.0 GT/s | 128b/130b | 编码效率提升 |
| 4.0 | 16.0 GT/s | 128b/130b | 再次翻倍 |
| 5.0 | 32.0 GT/s | 128b/130b | 信号完整性挑战加大 |
| **6.0** | **64.0 GT/s** | **PAM-4 + Flit** | 调制方式变革，引入 FEC |

## 与我相关
- PCIe 驱动/Agent 开发涉及配置空间读写、BAR 映射、MSI-X 中断配置，主要在 Ch.2、Ch.6、MSI 相关章节
- 如需理解 PCIe 拓扑枚举过程，重点看 Ch.1.3（拓扑）+ Ch.6（配置空间）
- Flit Mode 是 6.0 独有的，如果做 6.0 新特性适配需要重点关注 Ch.2.2.1.2

## 待验证
- Ch.3-5、Ch.7-10 的具体页码需在阅读时补充到速查表
- 安全 (IDE/DOE) 和 CXL 相关的附录内容需确认位置

### 按章节拆分的笔记（1 章 = 1 篇）

| 章节 | 笔记 | DWC 对应 |
|------|------|---------|
| Ch.1 Introduction | [[pcie-spec-ch1-intro]] | [[dwc-ch1-overview]] |
| Ch.2 Transaction Layer | [[pcie-spec-ch2-tlp]] | [[dwc-ch3-operations]] |
| Ch.3 Data Link Layer | [[pcie-spec-ch3-dll]] | [[dwc-ch3-operations]] |
| Ch.4 Physical Layer Logical | [[pcie-spec-ch4-phy-logical]] | [[dwc-ch2-architecture]] |
| Ch.5 Power Management | [[pcie-spec-ch5-power]] | [[dwc-ch3-operations]] |
| Ch.6 System Architecture | [[pcie-spec-ch6-system]] | [[dwc-ch3-operations]] |
| Ch.7 Software Init & Config | [[pcie-spec-ch7-init-config]] | [[dwc-ch4-signals]] |
| Ch.8 Electrical Sub-Block | [[pcie-spec-ch8-electrical]] | [[dwc-ch1-overview]] |
| Ch.9 SR-IOV | [[pcie-spec-ch9-sriov]] | [[dwc-ch3-operations]] |
| Ch.10 ATS | [[pcie-spec-ch10-ats]] | [[dwc-ch3-operations]] |

理解型笔记：[[msi-msix]]（MSI/MSI-X — 串联协议 Ch.6.1.4+Ch.7.7 + DWC Ch.3.9+Ch.4.10-11）

## 相关笔记
- [[dwc-pcie-ctl-dm-databook]] — DWC Databook，本规范的硬件实现参考
