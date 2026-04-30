# PCIe Spec Ch.6 — System Architecture（p669-908）

## 一句话总结
System Architecture 这一章定义了 PCIe 系统级机制——中断（MSI/MSI-X 的操作模型）、错误报告（AER）、电源相关的系统行为、配置空间的 Capability 发现机制、热插拔和设备状态转换等。它是"协议怎么用"的最大合集章。

## 标签
#pcie/protocol #pcie/spec-ch6 #pcie/system

## 来源
- 文档: [[pcie-base-spec-6.0.1]] Ch.6, p669-908
- 日期: 2022-08-29

## 笔记

### 章节结构

| 小节 | 页码 | 内容 |
|------|------|------|
| 6.1 Interrupts | p669 | MSI 和 MSI-X 的操作模型（怎么用，不是 Capability 结构本身） |
| 6.2 Error Signaling & Logging | — | AER 的错误分类、报告路径、Root Complex 的处理 |
| 6.3 Virtual Channel | — | VC 在系统层面的使用 |
| 6.4 Power Management System | — | PM 相关的系统行为 |
| 6.5 Hot-Plug | — | 热插拔的软件流程和 Indicator |
| 6.6 Link Speed/Speed Change | — | 速率变更的软件流程 |
| 6.7 Bandwidth Notification | — | 链路带宽变化通知机制 |
| 6.8 Device State Transitions | — | FLR、D3→D0 transition 等 |

### 核心概念

**MSI/MSI-X 操作模型（Ch.6.1.4）：**
- 这一节定义"如何使能和使用 MSI/MSI-X"，不是"Capability 结构长什么样"（那是 Ch.7.7 的事）
- MSI 配置（Ch.6.1.4.1）：允许多个向量但只有一组 Address+Data → 路由到同一组 CPU
- MSI-X 配置（Ch.6.1.4.2）：每个向量独立的 Address+Data → per-vector 负载均衡
- 理解型笔记 [[msi-msix]] 串联了这里的操作模型 + Ch.7.7 的 Capability 结构 + DWC Ch.3.9 的硬件实现

**AER 系统行为（Ch.6.2）：**
- Correctable → 计数器 + 可选地发 ERR_COR Message
- Uncorrectable Non-Fatal → 记录 + ERR_NONFATAL Message
- Uncorrectable Fatal → 记录 + ERR_FATAL Message → 可能触发 Link Down
- Root Complex 收到 ERR_* Message → 可能产生系统中断（SCI/SMI/MSI）
- 与 AER Capability 的关系：Ch.6.2 定义"系统怎么响应错误"，Ch.7.8 定义"寄存器怎么记录错误"

**速率变更（Ch.6.6）：**
- 软件写 Link Control 2 的 Target Link Speed
- 硬件通过 LTSSM Recovery 状态重新训练（不经过 Polling/Configuration）
- 参见 [[pcie-spec-ch4-phy-logical]] 的 Recovery 状态定义

### 跨文档桥接

- **MSI/MSI-X 操作模型**：Spec Ch.6.1.4 说"怎么用" → DWC [[dwc-ch3-operations]] Ch.3.9 说"硬件怎么生成/接收中断 TLP"
- **AER 系统行为**：Spec Ch.6.2 说"错误的系统级响应" → DWC [[dwc-ch3-operations]] Ch.3.7 RAS 实现了 ECRC/Data Protection/DES 三层保护
- **热插拔**：Spec Ch.6.5 定义 → DWC [[dwc-ch3-operations]] 的相关实现
- **FLR**：Spec Ch.6.8 定义 → DWC [[dwc-ch3-operations]] Ch.3.21 描述了 FLR 对 DMA/HDMA/AXI Bridge 的影响

## 相关笔记
- [[pcie-base-spec-6.0.1]] — 规范总索引
- [[pcie-spec-ch7-init-config]] — Ch.7 Capability 结构（MSI/MSI-X、AER 的寄存器布局）
- [[msi-msix]] — MSI/MSI-X 理解型笔记（串联操作模型 + Capability + DWC 实现）
- [[dwc-ch3-operations]] — DWC 的中断生成/接收、RAS、FLR、电源管理
