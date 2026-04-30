# PCIe Spec Ch.3 — Data Link Layer（p277-318）

## 一句话总结
Data Link Layer 夹在 Transaction Layer 和 Physical Layer 之间，用 Sequence Number + LCRC + ACK/NAK 协议确保 TLP 在不可靠的物理链路上可靠传输；同时维护流控信用初始化协议（InitFC），将 Physical Layer 的 bit 错误转化为 DLL 层的重传。

## 标签
#pcie/protocol #pcie/spec-ch3 #pcie/dll

## 来源
- 文档: [[pcie-base-spec-6.0.1]] Ch.3, p277-318
- 日期: 2022-08-29

## 笔记

### 章节结构

| 小节 | 页码 | 内容 |
|------|------|------|
| 3.1 Overview | p277 | DLL 层职责概述 |
| 3.2 Data Link Control & Management SM | p278 | DLL 层自身的状态机（DL_Inactive → DL_Init → DL_Active） |
| 3.3 Data Link Feature Exchange | p282 | DLL 层能力交换（Flit Mode / Non-Flit Mode 协商） |
| 3.4 Flow Control Init Protocol | p284 | FC 信用初始化：InitFC1/InitFC2 DLLP 交换 |
| 3.5 Data Link Layer Packets (DLLPs) | p292 | DLLP 类型：Ack/Nak/UpdateFC/InitFC/PM/Vendor |
| 3.6 Data Integrity Mechanisms | p302 | LCRC 计算、Sequence Number 分配、Replay Buffer、ACK/NAK 处理 |

### 核心概念

**发送端流程（Ch.3.6.2）：**
```
上层给 TLP → 分配递增 Sequence Number(12-bit) → 计算 LCRC(32-bit CRC)
→ 存入 Replay Buffer → 发送到 Physical Layer
→ 等对端的 ACK/NAK DLLP
→ 收到 ACK(N) → Replay Buffer 释放 Seq# ≤ N 的所有 TLP
→ 收到 NAK(N) → Replay Buffer 重发 Seq# ≥ N 的所有 TLP
```

**接收端流程（Ch.3.6.3）：**
```
从 Physical Layer 收帧 → 校验 LCRC → 
  ✓ 正确且 Seq# 连续 → 更新接收状态 → 发 ACK DLLP
  ✗ LCRC 错 或 Seq# 跳号 → 发 NAK DLLP (指定期望的 Seq#)
```

**DLLP 类型（Ch.3.5）：**

| DLLP | 方向 | 含义 |
|------|------|------|
| Ack | → | 确认收到 Seq# N，释放发送端 Replay Buffer |
| Nak | → | 要求重传 Seq# N 起的所有 TLP |
| InitFC1/InitFC2 | ↔ | FC 信用初始化（三类信用分别宣告） |
| UpdateFC | → | 信用释放更新（上层取走 TLP 后告知对端） |
| PM_Enter_L1 等 | ↔ | 电源管理握手（进入/退出 L1） |
| Vendor | ↔ | 厂商自定义 |

**LCRC vs ECRC：**
- LCRC (Ch.3.6)：**hop-by-hop**，每段链路独立校验，保证逐段可靠
- ECRC (Ch.2.7)：**end-to-end**，源设备到目的设备，中间 Switch 不修改

### 跨文档桥接

- **ACK/NAK 和 Replay**：协议 Ch.3.6 定义 → DWC [[dwc-ch3-operations]] Ch.3.3.3-3.3.4 实现 ACK/NAK 调度和 Replay Buffer 管理
- **FC 初始化**：协议 Ch.3.4 定义 → DWC [[dwc-ch3-operations]] Ch.3.10 实现 Scaled Flow Control（Flit Mode 适配）
- **Flit Mode DLLP**：Spec Ch.3.6.2.3 (p312) 定义 Flit Mode 下的 DLLP 处理变化 → [[pcie-spec-ch2-tlp]] 的 Flit Mode 格式定义

## 相关笔记
- [[pcie-base-spec-6.0.1]] — 规范总索引
- [[pcie-spec-ch2-tlp]] — TLP 格式（DLL 包装的对象）
- [[pcie-spec-ch4-phy-logical]] — Physical Layer（DLL 的下层）
- [[dwc-ch3-operations]] — DWC 的 ACK/NAK 调度和流控实现
