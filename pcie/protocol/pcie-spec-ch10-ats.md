# PCIe Spec Ch.10 — ATS（p1469+）

## 一句话总结
ATS (Address Translation Services) 让 PCIe 设备缓存 CPU 侧的地址转换结果（IOVA→PA），避免每次 DMA 都通过 IOMMU 查表——对高吞吐设备（GPU、网卡）的 DMA 延迟有关键影响。

## 标签
#pcie/protocol #pcie/spec-ch10 #pcie/ats

## 来源
- 文档: [[pcie-base-spec-6.0.1]] Ch.10, p1469+
- 日期: 2022-08-29

## 笔记

### 章节结构

| 小节 | 内容 |
|------|------|
| 10.1 ATS Overview | Address Translation Cache 在设备侧的工作模型 |
| 10.2 ATS Protocol | Translation Request/Completion 的 TLP 格式和规则 |
| 10.3 ATS Extended Capability | ATS Capability 的寄存器布局 |

### 核心概念

- **问题**：IOMMU 为每个 DMA 做地址翻译 → 每笔 DMA 都查页表 → 延迟高
- **ATS 方案**：设备向 IOMMU 发 Translation Request，拿到 Translation Completion（含 IOVA→PA 映射）后缓存到本地 ATC（Address Translation Cache）
- 后续 DMA 用缓存好的 PA，不经过 IOMMU 查表
- IOMMU 有页表更新时发 Invalidation Request → 设备清掉对应 ATC entry

### 跨文档桥接

- DWC [[dwc-ch3-operations]] Ch.3.13 实现了 ATS 的 Requester 侧
- ATS 通常与 PASID（Ch.3.15, p301）和 PRS（Ch.3.14, p300）一起使用，构成完整的虚拟化地址转换栈
- DWC [[dwc-ch8-ccix]] CCIX 协议也涉及地址转换

## 相关笔记
- [[pcie-base-spec-6.0.1]] — 规范总索引
- [[pcie-spec-ch9-sriov]] — SR-IOV 下 ATS 的用法
- [[dwc-ch3-operations]] — DWC 的 ATS 实现 + PASID/PRS
