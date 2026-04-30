# DWC Databook Ch.7 — HDMA Controller（p601-628）

## 一句话总结
HDMA (Hierarchical DMA) 是 DWC 的高级 DMA 引擎——比 Legacy DMA 多出独立读写通道、灵活的链接列表描述符、Outbound/Inbound 独立配置，适合高吞吐、多队列的现代 PCIe 设备（如 NVMe、RDMA NIC）。

## 标签
#pcie/databook #pcie/dwc-ch7

## 来源
- 文档: [[dwc-pcie-ctl-dm-databook]] Ch.7, p601-628
- 版本: 6.00a, June 2022

## 笔记

### 章节结构

| 小节 | 页码 | 内容 |
|------|------|------|
| 7.1 Overview | p601+ | HDMA 总体架构 |
| 7.2 Read/Write Channel | — | 独立的读写 DMA 通道（可多通道并行） |
| 7.3 Descriptor Architecture | — | 链接列表 vs Ring Buffer 描述符模式 |
| 7.4 Interrupt/Error Handling | p611 | MSI/MSI-X 完成通知 |

### 与 Legacy DMA 的差异

| | Legacy DMA [[dwc-ch6-legacy-dma]] | HDMA |
|---|---|---|
| 通道数 | 有限 | 多通道并行 |
| 描述符模式 | 只支持链表 | 链表 + Ring Buffer 双模式 |
| 读写通道 | 共享 | 独立 Read Channel / Write Channel |
| 适合场景 | 简单数据搬移 | NVMe、高吞吐数据传输 |

### 跨文档桥接

- HDMA 的 AXI Master → [[dwc-ch5-amba]] AXI 桥接
- HDMA 完成中断 → [[dwc-ch3-operations]] Ch.3.9 MSI/MSI-X
- FLR 清理 → [[dwc-ch3-operations]] Ch.3.21

## 相关笔记
- [[dwc-pcie-ctl-dm-databook]] — Databook 总索引
- [[dwc-ch6-legacy-dma]] — Legacy DMA 对比
- [[dwc-ch5-amba]] — AXI 桥接
