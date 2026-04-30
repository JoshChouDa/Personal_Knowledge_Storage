# PCIe Spec Ch.9 — SR-IOV（p1433-1468）

## 一句话总结
SR-IOV (Single Root I/O Virtualization) 让一个物理 PCIe Function 虚拟出多个 Virtual Functions (VF)，每个 VF 有独立的配置空间、BAR 和 MSI-X 向量，VM 可以直接和 VF 交互而不经过 Hypervisor 做 MMIO 模拟——消除了虚拟化 I/O 的主要性能瓶颈。

## 标签
#pcie/protocol #pcie/spec-ch9 #pcie/virtualization

## 来源
- 文档: [[pcie-base-spec-6.0.1]] Ch.9, p1433-1468
- 日期: 2022-08-29

## 笔记

### 章节结构

| 小节 | 内容 |
|------|------|
| 9.1 SR-IOV Overview | PF/VF 关系、每种 Function 类型的规则 |
| 9.2 SR-IOV Extended Capability | SR-IOV 的寄存器结构（PF 侧的 VF 管理寄存器） |
| 9.3 VF Configuration | VF 的配置空间（Minimal Capability Set） |
| 9.4 ARI (Alternative Routing-ID) | 扩展 Device Number 空间以支持更多 VF |
| 9.5 Address Translation Services | ATS 的 SR-IOV 下的使用 |

### 核心概念

**PF (Physical Function) vs VF (Virtual Function)：**
- PF：完整的 PCIe Function，有全功能配置空间，负责管理 VF
- VF：轻量 Function，只有最小 Capability 集（BAR + MSI-X + Vendor Specific），由 PF 的 SR-IOV Capability 分配资源
- VF 的数量和 BAR 大小由 PF 的 SR-IOV Capability 配置

**ARI（Ch.9.4）：**
- 传统 PCIe：Bus(8) + Device(5) + Function(3) → 每个 Bus 最多 32 Device
- ARI：Bus(8) + **Function(8)** → 每个 Bus 最多 256 Function（支持大量 VF）

### 跨文档桥接

- DWC [[dwc-ch3-operations]] Ch.3.20 实现了 SR-IOV 的完整硬件支持：可编程 VF 分配、Extensible IOV、AXI Operational Considerations
- DWC [[dwc-ch3-operations]] Ch.3.21 FLR 在 SR-IOV 下的行为（每个 VF 可独立 FLR）
- MSI-X 在 SR-IOV 下：每个 VF 有独立的 MSI-X Table（DWC [[dwc-ch3-operations]] 附录 E.5, p769）

## 相关笔记
- [[pcie-base-spec-6.0.1]] — 规范总索引
- [[pcie-spec-ch10-ats]] — ATS 地址转换服务
- [[pcie-spec-ch7-init-config]] — Ch.7 Capability 结构（SR-IOV Extended Capability 的寄存器布局）
- [[dwc-ch3-operations]] — DWC 的 SR-IOV 实现
