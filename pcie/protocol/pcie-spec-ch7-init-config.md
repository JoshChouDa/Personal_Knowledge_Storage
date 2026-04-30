# PCIe Spec Ch.7 — Software Init & Configuration（p909-1318）

## 一句话总结
这一章是整个 PCIe 软件枚举的"寄存器手册"——定义 Type 0/1 Configuration Header 的每一 bit、PCI Express Capability、MSI/MSI-X Capability、AER Capability 的各种 Extended Capability 的寄存器布局，驱动开发者日常查阅最多的章节。

## 标签
#pcie/protocol #pcie/spec-ch7 #pcie/config

## 来源
- 文档: [[pcie-base-spec-6.0.1]] Ch.7, p909-1318
- 日期: 2022-08-29

## 笔记

### 章节结构

| 小节 | 页码 | 内容 |
|------|------|------|
| 7.1-7.5 Configuration Top/Mechanism | p909+ | ECAM、配置访问规则、PCIe Enhanced Configuration |
| 7.6 PCI Express Capability | — | PCIe Capability 结构（链路能力/状态/控制） |
| **7.7 MSI / MSI-X** | **p1016/1024** | **MSI/MSI-X Capability 的完整寄存器定义** |
| 7.8 AER Capability | — | Advanced Error Reporting Extended Capability |
| 7.9 ARI Capability | — | Alternative Routing-ID Interpretation |
| 7.10 SR-IOV Extended Capability | — | 虚拟化扩展能力 |
| 7.11 Secondary PCI Express Extended Capability | — | 各种功能 Capability（VC、PM、DPA、LTR、ACS、TPH 等） |
| 7.12-7.31 | — | 其他 Extended Capability（DPC、PTM、IDE 等） |

### 核心概念

**MSI Capability 结构（Ch.7.7.1, p1016）：**

| Offset | 字段 | 说明 |
|--------|------|------|
| 00h | Capability ID (05h) + Next Ptr | Capability 链表 |
| 02h | Message Control | Enable + Multiple Message Capable(3-bit) + Enable(3-bit) + 64-bit Addr Capable + Mask Capable |
| 04h | Message Address (Low) | 32-bit 目标地址 |
| 08h | Message Address (High) | 仅 64-bit 模式 |
| 08h or 0Ch | Message Data | 16-bit（实际值取决于向量） |

**MSI-X Capability 结构（Ch.7.7.2, p1024）：**

| Offset | 字段 | 说明 |
|--------|------|------|
| 00h | Capability ID (11h) + Next Ptr | Capability 链表 |
| 02h | Message Control | Enable + Function Mask + Table Size(11-bit) |
| 04h | Table Offset/BIR | BAR Index(3-bit) + Table Offset(29-bit) |
| 08h | PBA Offset/BIR | BAR Index(3-bit) + PBA Offset(29-bit) |

**MSI-X Table Entry（在 BAR 空间内，不是 Capability 寄存器）：**
- Message Address (64-bit)
- Message Data (32-bit)
- Vector Control (32-bit: 1bit Mask + 保留)

**AER Extended Capability（Ch.7.8）：**
- Correctable Error Status/Mask
- Uncorrectable Error Status/Mask/Severity
- TLP Prefix Log / Header Log

### 跨文档桥接

- **配置空间结构**：Spec Ch.7 定义了所有寄存器 → DWC [[dwc-ch3-operations]] Ch.3.6 通过 LBC（CPU 侧）和 DBI（内部逻辑）访问这些寄存器
- **配置空间访问方式**：DWC [[dwc-ch4-signals]] Ch.4.8-4.9 定义了 DBI 和 ELBI 的硬件信号时序
- **MSI/MSI-X Capability**：这里定义寄存器 → DWC [[dwc-ch3-operations]] Ch.3.9 硬件读这些寄存器来构造中断 Memory Write TLP
- **AER Capability**：这里定义寄存器 → DWC [[dwc-ch3-operations]] Ch.3.7 RAS 实现 ECRC + DES 错误注入，与 AER 寄存器联动

## 相关笔记
- [[pcie-base-spec-6.0.1]] — 规范总索引
- [[pcie-spec-ch6-system]] — Ch.6 定义 MSI/MSI-X/AER 的"操作模型"（怎么用），Ch.7 定义"寄存器布局"（长什么样）
- [[dwc-ch3-operations]] — DWC 如何访问和使用这些 Capability 寄存器
- [[dwc-ch4-signals]] — DBI/ELBI 信号接口
- [[msi-msix]] — MSI/MSI-X 理解型笔记
