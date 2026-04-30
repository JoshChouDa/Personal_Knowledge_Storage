# DWC Databook Ch.4 — Signal Interfaces（p427-468）

## 一句话总结
DWC 控制器的所有外部信号接口——XALI（TX Client / RX Target，控制器与用户逻辑的接口）、FC-XALI、DBI/ELBI（寄存器访问）、MSI/MSI-X Interface、VMI、SII 等。是 RTL 集成和 FPGA 验证时查阅最多的章节。

## 标签
#pcie/databook #pcie/dwc-ch4

## 来源
- 文档: [[dwc-pcie-ctl-dm-databook]] Ch.4, p427-468
- 版本: 6.00a, June 2022

## 笔记

### 章节结构

| 小节 | 页码 | 接口 | 用途 |
|------|------|------|------|
| 4.1 Transmit (XALI0/1/2) | p428 | XALI | 用户逻辑→控制器，发送 TLP 请求 |
| 4.2 FC-Transmit (FC-XALI) | p437 | FC-XALI | FC 信用管理的发送侧 |
| 4.3 CCIX Transmit (XALI_CCIX) | p438 | XALI_CCIX | CCIX 协议 TLP 发送 |
| 4.4 Receive Bypass (RBYP) | p441 | RBYP | TLP 旁路接收 |
| 4.5 Receive Request (TRGT1) | p442 | TRGT1 | 控制器→用户逻辑，收到 Memory/IO Request |
| 4.6 FC-Receive (FC-TRGT1) | p445 | FC-TRGT1 | FC 的接收侧接口 |
| 4.7 CCIX Receive (TRGT1_CCIX) | p446 | TRGT1_CCIX | CCIX TLP 接收 |
| **4.8 DBI** | **p449** | DBI | Data Bus Interface — 访问 PCIe 配置空间 |
| **4.9 ELBI** | **p451** | ELBI | External Local Bus — CPU 访问 DWC 内部寄存器 |
| **4.10 MSI Interface** | **p453** | MSI | MSI 信号接口 |
| **4.11 MSI-X Interface** | **p455** | MSI-X | MSI-X Table 硬件访问接口 |
| 4.12 VMI | p457 | VMI | Vendor Message Interface |
| 4.13 SII | p458 | SII | System Information Interface |

### 核心接口解读

**DBI（Ch.4.8, p449）：**
- 控制器内部逻辑访问 PCIe 配置空间的硬件接口
- 协议：标准的 req/grant/addr/data 握手
- 关键时序：DBI 写入→硬件更新配置空间 Shadow → 下一个周期可读

**ELBI（Ch.4.9, p451）：**
- CPU 通过 ELBI 直接读写 DWC 内部所有寄存器
- 包括：控制器全局配置、Port Logic、PHY 控制、iATU Region（[[dwc-ch3-operations]] Ch.3.12）
- 访问空间 = DBI 访问的配置空间 + 非配置空间的内部寄存器

**MSI Interface（Ch.4.10, p453）：**
- 配置参数→寄存器→I/O 的三层映射关系
- 软件写 Message Address → DBI → 硬件自动读取 → 用于构造 MSI MWr TLP
- MSI 生成不需要外部逻辑参与，DWC 内部自动化

**MSI-X Interface（Ch.4.11, p455）：**
- MSI-X Table 在设备 BAR 空间里（通常由 ELBI 预写）
- 硬件在中断事件触发时通过内部总线读 Table Entry → 取出 Address/Data → 构造 MWr
- PBA 由硬件自主维护：Vector Mask 解除后 PBA bit 自动清零

### 跨文档桥接

- DBI/ELBI → [[dwc-ch3-operations]] Ch.3.6 寄存器访问逻辑
- MSI/MSI-X Interface → [[dwc-ch3-operations]] Ch.3.9 中断生成/接收 → Spec [[pcie-spec-ch7-init-config]] Ch.7.7 Capability 结构
- XALI TX → TX Arbitration ([[dwc-ch3-operations]] Ch.3.3)
- TRGT1 RX → RX Filtering/Routing ([[dwc-ch3-operations]] Ch.3.4)

## 相关笔记
- [[dwc-pcie-ctl-dm-databook]] — Databook 总索引
- [[dwc-ch3-operations]] — 各接口背后的操作逻辑
- [[pcie-spec-ch7-init-config]] — 配置空间（DBI 访问的对象）
