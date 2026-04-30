# PCIe Spec Ch.8 — Electrical Sub-Block（p1319-1432）

## 一句话总结
Electrical Sub-Block 定义不同速率下的电气参数——TX/RX 的电压摆幅、抖动预算、眼图模板、信号完整性要求，是硬件设计和 SI 仿真的参考基准，纯模拟/电气工程域。

## 标签
#pcie/protocol #pcie/spec-ch8 #pcie/electrical

## 来源
- 文档: [[pcie-base-spec-6.0.1]] Ch.8, p1319-1432
- 日期: 2022-08-29

## 笔记

### 章节结构

| 小节 | 内容 |
|------|------|
| 8.1 Introduction | 电气规范的范围 |
| 8.2 Transmitter Specifications | TX 电压、抖动、眼图 |
| 8.3 Receiver Specifications | RX 灵敏度、抖动容忍度 |
| 8.4 Channel Specifications | 信道（PCB 走线 + 连接器）的插损/回损预算 |
| 8.5 Reference Clock | 参考时钟的抖动要求 |
| 8.6 PAM-4 Electrical (Gen6) | PCIe 6.0 PAM-4 的电气特性 |

### 核心概念

- 电气规范不涉及协议逻辑——它规定的是模拟域的物理参数
- 各代速率对 Channel 插损的要求逐渐严格：从 Gen3 的 ~20dB 到 Gen6 的 ~36dB+（需要更复杂的 EQ）
- PAM-4 的 3 个眼图开口远小于 NRZ 的 1 个——这是引入 FEC 的根本原因

### 跨文档桥接

- 电气规范 → DWC [[dwc-ch1-overview]] Ch.1.4.4 Controller-PHY 兼容性矩阵
- DWC 控制器的 Physical Layer 逻辑（[[dwc-ch2-architecture]] Ch.2.3 时钟）驱动外部 PHY 满足这些电气要求
- DWC [[dwc-ch4-signals]] 中的 XALI 接口就是连接 Controller（逻辑域）和 PHY（电气域）的标准接口

## 相关笔记
- [[pcie-base-spec-6.0.1]] — 规范总索引
- [[pcie-spec-ch4-phy-logical]] — Physical Layer Logical Block
- [[dwc-ch1-overview]] — DWC 的 Controller-PHY 兼容性
- [[dwc-ch4-signals]] — XALI 信号接口
