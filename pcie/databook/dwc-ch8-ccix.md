# DWC Databook Ch.8 — CCIX（p629-660）

## 一句话总结
CCIX (Cache Coherent Interconnect for Accelerators) 扩展 PCIe 以支持缓存一致性——让加速器（GPU、FPGA）能访问 Host CPU 的缓存层次，实现透明的共享内存，避免显式的 cache flush/invalidate。

## 标签
#pcie/databook #pcie/dwc-ch8

## 来源
- 文档: [[dwc-pcie-ctl-dm-databook]] Ch.8, p629-660
- 版本: 6.00a, June 2022

## 笔记

### 章节结构

| 小节 | 内容 |
|------|------|
| 8.1 CCIX Overview | CCIX 协议简介 |
| 8.2 CCIX Transaction Layer | CCIX 的事务类型和 TLP 映射 |
| 8.3 CCIX Transmit/Receive | XALI_CCIX 和 TRGT1_CCIX 接口 |

### 跨文档桥接

- CCIX 的 TLP 格式扩展 → Spec [[pcie-spec-ch2-tlp]] 的 TLP 定义（CCIX 复用 PCIe TLP 基础设施）
- CCIX Transmit/Receive 接口 → [[dwc-ch4-signals]] Ch.4.3/4.7

## 相关笔记
- [[dwc-pcie-ctl-dm-databook]] — Databook 总索引
- [[dwc-ch4-signals]] — XALI_CCIX 信号接口
