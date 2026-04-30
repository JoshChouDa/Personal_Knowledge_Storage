# PCIe 知识地图 (MOC)

PCIe 知识导航页。拆分原则：**1 章 = 1 篇笔记**，严格按文档自己

的章节目录拆分。跨文档的桥接链接写在每篇笔记的"跨文档桥接"和"相关笔记"中。

## 协议规范（PCIe Base Spec 6.0.1）

| Ch | 笔记 | 核心内容 |
|----|------|---------|
| 1 | [[pcie-spec-ch1-intro]] | 拓扑 (RC/EP/Switch)、分层模型 |
| 2 | [[pcie-spec-ch2-tlp]] | TLP 格式、四种事务、路由、流控、ECRC |
| 3 | [[pcie-spec-ch3-dll]] | DLLP、ACK/NAK、重传、FC 信用初始化 |
| 4 | [[pcie-spec-ch4-phy-logical]] | 编码演进、LTSSM、Equalization |
| 5 | [[pcie-spec-ch5-power]] | D-states、L-states、ASPM、L1 Substates |
| 6 | [[pcie-spec-ch6-system]] | MSI/MSI-X 操作模型、AER 系统行为、热插拔 |
| 7 | [[pcie-spec-ch7-init-config]] | 配置空间、Capability 结构（MSI/MSI-X/AER 寄存器） |
| 8 | [[pcie-spec-ch8-electrical]] | 电气规范（TX/RX 参数、眼图） |
| 9 | [[pcie-spec-ch9-sriov]] | SR-IOV、ARI |
| 10 | [[pcie-spec-ch10-ats]] | ATS 地址转换服务 |

## DWC 控制器（Databook v6.00a）

| Ch | 笔记 | 核心内容 |
|----|------|---------|
| 1 | [[dwc-ch1-overview]] | 产品概述、Gen6 Multistream、Controller-PHY 兼容性 |
| 2 | [[dwc-ch2-architecture]] | 架构、RAM(ECC)、时钟(CX_FREQ_STEP_EN)、复位、RX 队列 |
| 3 | [[dwc-ch3-operations]] | **核心大章**：TLP 收发、寄存器访问、RAS、中断、流控、iATU、PM、SR-IOV 等 |
| 4 | [[dwc-ch4-signals]] | XALI、DBI、ELBI、MSI/MSI-X Interface、VMI |
| 5 | [[dwc-ch5-amba]] | AXI Bridge、MSI-GIC、Order Buffer |
| 6 | [[dwc-ch6-legacy-dma]] | Legacy DMA 描述符链 |
| 7 | [[dwc-ch7-hdma]] | HDMA 多通道、Ring Buffer 描述符 |
| 8 | [[dwc-ch8-ccix]] | CCIX 缓存一致性 |
| 9 | [[dwc-ch9-usb4]] | USB4 PCIe 隧道 |
| 10 | [[dwc-ch10-ide]] | IDE 加密与完整性 |
| 11 | [[dwc-ch11-automotive]] | 车规特性 (FuSa) |
| 12 | [[dwc-ch12-embedded-ep]] | Embedded Endpoint |
| 13 | [[dwc-ch13-parameters]] | 参数、信号、寄存器清单 |

## 理解型笔记

| 笔记 | 覆盖 |
|------|------|
| [[msi-msix]] | MSI/MSI-X：协议 Ch.6.1.4+Ch.7.7 + DWC Ch.3.9+Ch.4.10-11+Ch.5.4.4 |

## 索引笔记（原始文档总入口）

- [[pcie-base-spec-6.0.1]] — Spec 全本索引
- [[dwc-pcie-ctl-dm-databook]] — Databook 全本索引
