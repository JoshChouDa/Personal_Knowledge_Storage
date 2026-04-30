# PCIe Spec Ch.4 — Physical Layer Logical Block（p319-612）

## 一句话总结
Physical Layer Logical Sub-block 负责编码（8b/10b → 128b/130b → PAM-4）、加扰、链路训练（LTSSM）、Ordered Sets 和链路电源状态（L0s/L1/L2），是 PCIe 代际演进变化最大的部分——每一代速率提升都体现在这层。

## 标签
#pcie/protocol #pcie/spec-ch4 #pcie/phy

## 来源
- 文档: [[pcie-base-spec-6.0.1]] Ch.4, p319-612
- 日期: 2022-08-29

## 笔记

### 章节结构

| 小节 | 页码 | 内容 |
|------|------|------|
| 4.1 Introduction | p319 | Physical Layer 的 Logical 与 Electrical 分工 |
| 4.2 Logical Sub-block | p319 | 编码、加扰、SKP OS、LTSSM、链路电源 |
| 4.2.1 8b/10b Encode (2.5/5.0 GT/s) | p321 | 传统编码、K-Codes |
| 4.2.2 128b/130b Encode (8.0+ GT/s) | — | Gen3+ 的 Block 编码 + Scrambler |
| 4.2.3 PAM-4 Encode (64.0 GT/s) | — | Gen6 四电平编码 |
| 4.2.4 LTSSM | — | 链路训练与状态机 |
| 4.2.5 Link Power Management | — | L0s/L1/L2 状态定义和进入/退出 |
| 4.2.6 Flit Mode Physical Layer | — | Gen6 Flit 的 Physical 层适配 |

### 核心概念

**编码演进：**

| Gen | 速率 | 编码 | 开销 | 关键变化 |
|-----|------|------|------|---------|
| 1-2 | 2.5/5.0 GT/s | 8b/10b | 20% | K-Codes 做 Framing |
| 3-5 | 8.0/16.0/32.0 GT/s | 128b/130b | ~1.5% | Scrambler + Block 对齐 |
| **6** | **64.0 GT/s** | **PAM-4** | — | Flit + FEC 抵消高误码 |

**LTSSM 状态（Ch.4.2.4）：**

```
Detect → Polling → Configuration → L0（正常）
             ↑                        ↕
        Hot Reset              L0s / L1（省电）
             ↑                        ↕
        Disabled    ←──────────  Recovery
```

| 状态 | 做了什么 | 核心 Ordered Set |
|------|---------|-----------------|
| Detect | 电气检测对端存在 | Receiver Detect |
| Polling | Bit Lock + Symbol Lock, 确定 Gen | TS1/TS2 |
| Configuration | 协商 Lane 数、Link 号、速率 | TS1/TS2（含配置字段） |
| L0 | 正常收发 TLP + DLLP | SKP OS（时钟补偿） |
| Recovery | 重新训练 | TS1/TS2（Bit Lock → Symbol Lock） |
| L0s | 单向省电 | EIEOS |
| L1 | 双向省电（需协商） | EIEOS + DLLP PM |
| Loopback | 测试模式 | TS1（Loopback 指示） |

**Equalization（Gen3+ 新增，Configuration 阶段内）：**
- Phase 1 → Phase 2 → Phase 3 多轮协商
- TX EQ：调整 Preset/Cursor/Post-cursor 系数
- RX EQ：自适应 CTLE + DFE
- Gen6 PAM-4 的 EQ 更复杂（4 电平 → 3 个眼图都需要 EQ）

### 跨文档桥接

- **LTSSM**：协议 Ch.4 是纯状态机定义 → DWC [[dwc-ch3-operations]] Ch.3.2 描述链路建立时的 Lane Resizing/Reversal 处理
- **编码变化**：协议定义了三种编码方案 → DWC [[dwc-ch2-architecture]] Ch.2.3 的时钟系统需要匹配不同速率
- **PAM-4 + Flit**：协议 Ch.4.2.3/4.2.6 → DWC [[dwc-ch1-overview]] Ch.1.3.1 Gen6 Multistream 是硬件支撑

## 相关笔记
- [[pcie-base-spec-6.0.1]] — 规范总索引
- [[pcie-spec-ch5-phy-electrical]] — Ch.5 Electrical Sub-Block（Logical 的电气基础）
- [[pcie-spec-ch3-dll]] — DLL 输出到 PHY 编码
- [[dwc-ch2-architecture]] — DWC 时钟和复位系统
- [[dwc-ch3-operations]] — DWC 链路建立
