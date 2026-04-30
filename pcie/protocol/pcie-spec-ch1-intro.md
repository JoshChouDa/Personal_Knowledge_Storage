# PCIe Spec Ch.1 — Introduction（p109-122）

## 一句话总结
PCIe 6.0.1 的第一章定义 PCIe 的总线拓扑（RC/Switch/EP 树形结构）、三层分层模型（Transaction/Data Link/Physical）和硬件-软件枚举模型，是理解整个 PCIe 架构的入口。

## 标签
#pcie/protocol #pcie/spec-ch1

## 来源
- 文档: [[pcie-base-spec-6.0.1]] Ch.1, p109-122
- 日期: 2022-08-29

## 笔记

### 章节结构

| 小节 | 页码 | 内容 |
|------|------|------|
| 1.1 An Evolving I/O Interconnect | p109 | PCIe 的设计目标和演进背景 |
| 1.2 PCI Express Link | p110 | Lane 的概念、点对点链路、差分信号 |
| 1.3 PCI Express Fabric Topology | p111 | RC、EP（Legacy/PCIe/RCiEP）、Switch、RCEC、PCIe-to-PCI Bridge |
| 1.4 HW/SW Model for Discovery & Configuration | p116 | 枚举模型、配置空间访问机制 |
| 1.5 PCI Express Layering Overview | p117 | 三层模型 + 层间接口 |

### 核心概念

**拓扑（Ch.1.3）：**
```
Root Complex (RC) ← CPU + 内存侧
    ├── PCIe Switch
    │       ├── Endpoint A
    │       └── Endpoint B
    └── Endpoint C (直连)
```

- **RC**：连接 CPU/内存和 PCIe 域，发起枚举，DMA 的目标
- **Switch**：Fan-out，不修改 TLP 内容，只看路由信息转发
- **EP**：终端设备（NVMe、GPU、网卡等）
- **RCiEP**（Root Complex Integrated Endpoint）：集成在 RC 内部的逻辑端点（不需要物理链路）

**分层模型（Ch.1.5）：**
```
+------------------+
| Transaction Layer|  ← 组装 TLP，定义事务类型
+------------------+
| Data Link Layer  |  ← ACK/NAK，可靠传输
+------------------+
| Physical Layer   |  ← 编码、串行发送、LTSSM
+------------------+
```

层间只通过标准接口通信，换一层不影响另一层。这就是 PCIe 能从 2.5GT/s 演进到 64GT/s 的关键——Physical Layer 变了但上层协议不变。

### 跨文档桥接

- DWC Databook [[dwc-ch1-overview]] 从 IP 产品角度描述了同样的拓扑角色（EP/RC/Dual Mode 的可配置性）
- DWC Databook [[dwc-ch2-architecture]] 的控制器架构块图直接对应这里的 1.5 分层模型

## 相关笔记
- [[pcie-base-spec-6.0.1]] — 规范总索引
- [[pcie-spec-ch2-tlp]] — Ch.2 Transaction Layer 详细定义
- [[dwc-ch1-overview]] — DWC 控制器产品概述
- [[dwc-ch2-architecture]] — DWC 架构实现
