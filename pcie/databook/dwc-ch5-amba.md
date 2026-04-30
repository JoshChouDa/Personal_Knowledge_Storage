# DWC Databook Ch.5 — AMBA（p469-540）

## 一句话总结
AMBA 章节定义 DWC 控制器的 AXI 总线桥接——将 AXI 总线事务转换为 PCIe TLP（AXI Master→PCIe EP/RP）和反向（PCIe TLP→AXI Slave），包括 LTIM（Latency Tolerance and Interrupt Moderation）、Order Buffer 和 MSI-GIC 接口，是实现 SoC 集成时最重要的互连章节。

## 标签
#pcie/databook #pcie/dwc-ch5

## 来源
- 文档: [[dwc-pcie-ctl-dm-databook]] Ch.5, p469-540
- 版本: 6.00a, June 2022

## 笔记

### 章节结构

| 小节 | 页码 | 内容 |
|------|------|------|
| 5.1 AXI Bridge Overview | p469+ | AXI ↔ PCIe 的桥接模型 |
| 5.2 AXI Master → PCIe | — | AXI Read/Write → Memory TLP |
| 5.3 PCIe → AXI Slave | — | Received Memory TLP → AXI transaction |
| 5.4 LTIM, Order Buffer, MSI-GIC | p534 | 延迟容忍 + 排序 + ARM GIC 中断桥接 |

### MSI-GIC（Ch.5.4.4, p538）

这是你和 DWC 在 XP 车规芯片中的 MSI64 实现直接相关的硬件模块：

- MSI-GIC 是一个可选桥接组件，将 PCIe MSI/MSI-X (Memory Write TLP) 转换为 ARM GIC 的中断信号
- **原理**：RC 发送一笔 MWr TLP → EP 侧的 MSI64 ITS Page 地址匹配 → 将 MWr 的 Data 当作中断向量号 → 转发给 GIC → EP CPU 响应中断
- 这解决了你提到的 "RC 给 EP 发中断" 的需求——通过 MSI 的地址路由把中断 TLP 送到 EP 侧

### 跨文档桥接

- AMBA → [[dwc-ch6-legacy-dma]] Legacy DMA + [[dwc-ch7-hdma]] HDMA 都基于 AXI 接口
- MSI-GIC → [[dwc-ch3-operations]] Ch.3.9 中断生成/接收 + [[msi-msix]] 理解型笔记中 RC→EP 中断的实践
- AXI Bridge 的操作注意事项 → [[dwc-ch3-operations]] Ch.3.21 FLR 对 AXI Bridge 的清理

## 相关笔记
- [[dwc-pcie-ctl-dm-databook]] — Databook 总索引
- [[dwc-ch6-legacy-dma]] — Legacy DMA
- [[dwc-ch7-hdma]] — HDMA
- [[msi-msix]] — MSI/MSI-X 理解型笔记（含 RC→EP MSI64 实践经验）
