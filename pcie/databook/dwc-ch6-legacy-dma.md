# DWC Databook Ch.6 — Legacy DMA（p541-600）

## 一句话总结
DWC 的传统 DMA 引擎——软件通过描述符链（Descriptor Chain）配置 DMA 传输，支持 Scatter-Gather、中断完成通知和错误处理，适合不需要 HDMA 多通道灵活性的简单数据传输场景。

## 标签
#pcie/databook #pcie/dwc-ch6

## 来源
- 文档: [[dwc-pcie-ctl-dm-databook]] Ch.6, p541-600
- 版本: 6.00a, June 2022

## 笔记

### 章节结构

| 小节 | 页码 | 内容 |
|------|------|------|
| 6.1 Overview | p541+ | Legacy DMA 架构概述 |
| 6.2 Descriptor Format | — | 描述符结构（SRC/DST/LEN/NEXT） |
| 6.3 DMA Channel Configuration | — | 通道配置寄存器 |
| 6.4 Interrupt/Error Handling | p547 | 完成中断和错误处理 |

### 跨文档桥接

- Legacy DMA vs HDMA → [[dwc-ch7-hdma]] 多通道 + 更灵活的描述符架构
- DMA 中断 → [[dwc-ch3-operations]] Ch.3.9 MSI/MSI-X 中断生成（DMA 完成时触发）
- AXI 桥接 → [[dwc-ch5-amba]] DMA 通过 AXI 总线访问内存
- FLR 对 DMA 的影响 → [[dwc-ch3-operations]] Ch.3.21（FLR 停止 DMA + 清理 Tag）

## 相关笔记
- [[dwc-pcie-ctl-dm-databook]] — Databook 总索引
- [[dwc-ch7-hdma]] — HDMA 对比
- [[dwc-ch5-amba]] — AXI 桥接
