# DWC Databook Ch.2 — Architecture（p55-110）

## 一句话总结
DWC 控制器架构设计：RAM 需求（Receive/Retry/FC Buffer，含 ECC 保护）、时钟系统（core_clk/aux_clk/AXI clk，含 Frequency Step Module 动态变速）、复位机制（PERST#/Hot Reset/FLR）和接收队列架构。

## 标签
#pcie/databook #pcie/dwc-ch2

## 来源
- 文档: [[dwc-pcie-ctl-dm-databook]] Ch.2, p55-110
- 版本: 6.00a, June 2022

## 笔记

### 章节结构

| 小节 | 页码 | 内容 |
|------|------|------|
| 2.1 Overview | p56 | 控制器架构块图 |
| 2.2 RAM Requirements | p66 | Receive/Retry/FC Buffer、External RAM、ECC 保护、尺寸计算 |
| 2.3 Clock Requirements | p70 | core_clk, aux_clk, AXI clk、CX_FREQ_STEP_EN、参考时钟移除 |
| 2.4 Reset Requirements | p92 | PERST#、Hot Reset、上电时序 |
| 2.5 Receive Queues | p103 | 接收队列架构与配置 |

### 时钟系统（Ch.2.3, p70）

**三个时钟域：**
| 时钟 | 用途 | 频率要求 |
|------|------|---------|
| `core_clk` | 控制器主逻辑 | 与链路速率成比例（不同 Gen 不同频率） |
| `aux_clk` | 辅助逻辑（寄存

器访问、电源管理） | 通常固定 ~125-250MHz |
| `axi_clk` | AXI Bridge（如果使能） | 独立于 PCIe 速率 |

**CX_FREQ_STEP_EN（Ch.2.3.3, p75）：**
- 传统速率变更：Gen3→Gen4→Gen5 需要经过 Recovery → Configuration → L0，延迟 ~ms 级
- Frequency Step Module (`CX_FREQ_STEP_EN=1`)：在 L1 期间平滑切换 core_clk 频率，避免完整的 LTSSM 重训
- 代码中常见的 `CX_FREQ_STEP_EN` 参数就是这个

**移除参考时钟（Ch.2.3.5, p79）：**
- SRIS (Separate Refclk Independent SSC) 场景下两边参考时钟不同源
- DWC 允许在 L1 期间完全关掉参考时钟，退出时靠本地振荡器恢复

### 复位（Ch.2.4, p92）

| 复位类型 | 触发源 | 影响范围 |
|---------|--------|---------|
| PERST# | 物理引脚 | 整个设备复位，回到 Detect 状态 |
| Hot Reset | TS1 Ordered Set | 链路复位（不经过 PERST#） |
| FLR | Function Level Reset | 单个 Function（Ch.3.21 详述） |

### 跨文档桥接

- 时钟系统 → Spec [[pcie-spec-ch4-phy-logical]] LTSSM 的速率变更 Recovery 状态
- CX_FREQ_STEP_EN → Spec [[pcie-spec-ch5-power]] L1 期间变速的硬件方案
- RAM ECC 保护 → Spec [[pcie-spec-ch6-system]] 错误报告（AER）
- 接收队列 → [[dwc-ch3-operations]] Ch.3.4 Receive TLP Processing 依赖这些队列

## 相关笔记
- [[dwc-pcie-ctl-dm-databook]] — Databook 总索引
- [[dwc-ch1-overview]] — 产品特性和限制
- [[dwc-ch3-operations]] — 控制器操作（依赖架构中的 RAM/时钟/复位）
- [[pcie-spec-ch4-phy-logical]] — LTSSM 和 Recovery 状态
