# PCIe Spec Ch.5 — Power Management（p613-668）

## 一句话总结
PCIe 电源管理分两层——设备级（D0-D3，软件可见）和链路级（L0/L0s/L0p/L1/L1.x/L2/L3，硬件自主），ASPM 是硬件自主将空闲链路降功耗的核心机制；L1 Substates（L1.1/L1.2）进一步降低待机功耗，是移动和嵌入式场景的关键。

## 标签
#pcie/protocol #pcie/spec-ch5 #pcie/power

## 来源
- 文档: [[pcie-base-spec-6.0.1]] Ch.5, p613-668
- 日期: 2022-08-29

## 笔记

### 章节结构

| 小节 | 页码 | 内容 |
|------|------|------|
| 5.1 Overview | p613 | PM 总体介绍 |
| 5.2 PCI Compatible PM | — | 兼容 PCI PM Capability（D0-D3） |
| 5.3 Native PCIe PM | — | PCIe 原生的 ASPM 机制 |
| 5.4 L1 Substates | — | L1.1（无 Clock）+ L1.2（无 Clock + 降压） |
| 5.5 L0p | — | PCIe 6.0 新增的 L0 低功耗子状态 |
| 5.6 Auxiliary Power | — | L2/L3 辅助电源 |

### 核心概念

**设备电源状态（软件可见）：**

| 状态 | 描述 | 配置空间访问 | 退出延迟 |
|------|------|-------------|---------|
| D0 | 正常运行 | 全功能 | — |
| D1/D2 | 中间睡眠（可选） | 受限 | 中 |
| D3hot | 深度睡眠 | 部分寄存器可读 | 较慢 |
| D3cold | 完全断电 | 不可访问 | 需重新枚举 |

**链路电源状态（硬件自主）：**

| 状态 | 退出延迟 | 方向 | 机制 |
|------|---------|------|------|
| L0 | — | 双向 | 正常工作 |
| L0s | ~100ns | 单向 | 无 TLP 时自动进入，有 TLP 时自动退出 |
| L0p | — | 双向 | PCIe 6.0 新增，Flit Mode 下的低功耗 L0 |
| L1 | ~10μs | 双向 | 需 DLLP PM 协商 |
| L1.1 | ~10μs | 双向 | 无参考时钟，PLL 可关 |
| L1.2 | ~30μs | 双向 | 无时钟 + 低电压 |
| L2 | 慢 | 双向 | 参考时钟关闭 |
| L3 | 最慢 | 双向 | 完全断电，Link Off |

**ASPM（Active State Power Management）：**
- 纯硬件机制，不需软件参与
- L0s：发送端空闲时自动进入，对端不感知
- L1：两端空闲时协商进入，节省更多功耗但退出延迟更大
- L1 Substates 需要软件通过 Capability 寄存器启用，但进入/退出本身是硬件做的

### 跨文档桥接

- **D-states & L-states**：协议定义了所有状态 → DWC [[dwc-ch3-operations]] Ch.3.18 实现了 L0s/L1/L1 Substates/L0p 的进入/退出条件
- **Power Domain Gating**：协议定义状态，而 DWC [[dwc-ch3-operations]] Ch.3.18.9 更进一步——独立门控控制器内部各模块
- **Emergency Power Reduction**（DWC Ch.3.18.10）：降速/降宽度应对热紧急——这是 DWC 独有的实现特性，协议只定义了 Recovery 状态作为载体
- **L1 Substates**：DWC [[dwc-ch3-operations]] Ch.3.18.2 的实现与协议 Ch.5.4 一一对应，但增加了 CX_FREQ_STEP_EN 变速的互动（[[dwc-ch2-architecture]] Ch.2.3.3）

## 相关笔记
- [[pcie-base-spec-6.0.1]] — 规范总索引
- [[pcie-spec-ch4-phy-logical]] — LTSSM 中的 L0s/L1/L2 状态定义
- [[dwc-ch2-architecture]] — DWC 时钟系统（与 L1 Substates 的参考时钟移除相关）
- [[dwc-ch3-operations]] — DWC 电源管理实现（Ch.3.18）
