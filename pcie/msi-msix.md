# MSI / MSI-X 中断机制

## 一句话总结
PCIe 中断从 INTx（模拟线中断）演进到 MSI（Message Signaled Interrupt，内存写事务发中断），再到 MSI-X（每向量独立地址+数据，支持更多向量和更好的平衡），核心动机是用 TLP 事务替代物理中断引脚，消除共享中断的软件查询开销。

## 标签
#pcie/interrupt #pcie/protocol #pcie/databook

## 来源
- 协议定义: [[pcie-spec-ch6-system]] Ch.6.1.4（MSI/MSI-X 操作模型）+ [[pcie-spec-ch7-init-config]] Ch.7.7（Capability 寄存器布局）+ [[pcie-spec-ch2-tlp]]（Memory Write TLP）
- DWC 实现: [[dwc-ch3-operations]] Ch.3.9（中断生成/接收）+ [[dwc-ch4-signals]] Ch.4.10-4.11（MSI/MSI-X Interface）+ [[dwc-ch5-amba]] Ch.5.4.4（MSI-GIC）
- 日期: 2026-04-30

## 笔记

### 为什么需要 MSI？—— 从 INTx 说起

PCI 时代只有 INTx（A/B/C/D 四根线），设备用物理引脚发出中断请求。问题很直接：
- **共享中断**：多设备共用一根线，ISR 必须遍历所有设备问"是不是你？"，性能差
- **四根线不够**：物理上限
- **依赖旁路信号**：中断走线独立于数据通道

PCIe 保留了对 INTx 的兼容（通过 Message Transactions 模拟——发送 Assert_INTx/Deassert_INTx Message TLP），但 MSI 是首选机制。

### MSI 的工作原理

MSI 的核心思想：**中断就是一次内存写事务**。设备往一个预配置的系统地址写一个预配置的数据值，CPU/中断控制器收到这次写入就知道是谁发生了什么。

从设备角度看，只需要三件事：
1. **Message Address** → 往哪写（系统分配的内存地址，通常映射到 APIC/LAPIC）
2. **Message Data**  → 写什么值（编码了中断向量号）
3. 发送一次 Memory Write TLP

协议对 MSI 的约束（[[pcie-base-spec-6.0.1]] Ch.6.1.4.1）：
- 最多可申请 32 个向量（Multiple Message Capable）
- 写入后不能修改 TLH 中的内容（上拉和下拉），需要通过 MSI Mask/Pending 位管理
- MSI 写入使用的 Memory Write TLP 必须使用 TC0

### MSI-X 的改进

MSI 有个结构性问题：**所有向量共用同一个 Message Address 和连续的 Message Data**。这导致：
- 所有中断都路由到同一组 CPU 核心（因为地址相同）
- 中断负载无法在多个 CPU 间分散
- 最多 32 个向量（对 NVMe 这类设备不够）

MSI-X 的解决方案（[[pcie-base-spec-6.0.1]] Ch.7.7.2）：
- **每向量独立的 Address + Data** → 每个中断向量可以路由到不同的 CPU 核心
- 通过 **MSI-X Table**（存放在设备 BAR 空间内的一片内存）实现：每个 entry 包含独立的 Message Address、Message Data、Vector Control
- 最多支持 2048 个向量
- 用 **PBA（Pending Bit Array）** 替代 MSI 的 Pending Bits 寄存器，大小可扩展

```
MSI:  所有向量 → 同一地址 → 同一 CPU（或单组 CPU）
MSI-X: 向量0 → 地址0 → CPU0
       向量1 → 地址1 → CPU1
       ...
       向量N → 地址N → CPUn    ← 真正的 per-vector 负载均衡
```

### DWC 控制器的实现（[[dwc-pcie-ctl-dm-databook]] Ch.3.9）

DWC Databook 把中断逻辑按角色分开：

| 方面 | DWC 章节 | 要点 |
|------|---------|------|
| **中断生成 (USP)** | Ch.3.9.1 (p250) | 控制器作为 Upstream Port 时生成 MSI/MSI-X TLP 的逻辑 |
| **中断接收 (DSP)** | Ch.3.9.2 (p257) | 控制器作为 Downstream Port 时接收并转发 MSI/MSI-X 的规则 |
| **MSI 信号接口** | Ch.4.10 (p453) | MSI 的协议规则和时序，配置参数→寄存器→I/O 的关系 |
| **MSI-X 信号接口** | Ch.4.11 (p455) | MSI-X Table 的硬件访问接口，PBA 的维护逻辑 |

**生成侧 (USP) 的关键点**：
- 需要将软件配置的 MSI/MSI-X Capability 映射到实际的 Memory Write TLP 生成
- Mask/Pending 位的硬件处理（写入后的屏蔽逻辑）
- MSI-X Table 通常映射到设备的 BAR 空间，控制器通过内部接口读取 Table 来构造 TLP

**接收侧 (DSP) 的关键点**：
- 收到 MSI/MSI-X TLP 后需要正确路由到上游
- 在 SR-IOV 场景下，不同 VF 的 MSI-X 需要做地址转换（见 [[dwc-pcie-ctl-dm-databook]] 附录 E.5, p769）

### 协议 → 实现的映射关系

| 协议定义（Base Spec） | DWC 硬件实现（Databook） |
|----------------------|------------------------|
| MSI Capability Structure (Ch.7.7.1) → Message Address/Data/Mask/Pending 寄存器 | Ch.3.9.1 生成逻辑读取这些寄存器构造 Memory Write TLP |
| MSI-X Table Structure (Ch.7.7.2) → 每向量独立 Address+Data | Ch.4.11 MSI-X Interface 访问 Table，Ch.3.9.1 按需读出对应 entry |
| PBA (Ch.7.7.2.9) → Pending Bit Array 的位图 | Ch.4.11 的硬件维护逻辑 |
| Multiple Message Enable × Multiple Message Capable → 分配的向量数 | Ch.3.9.1 决定最多可生成的不同 Data 值数量 |
| Function Mask (MSI-X) → 全局禁用所有向量 | Ch.3.9.1 的门控逻辑 |

### 调试和开发的关键点

```
软件视角:
  配置 Capability → Enable MSI/MSI-X → 写 BAR 内的 MSI-X Table → unmask 向量 → 等中断

硬件视角 (DWC):
  [事件发生] → [查 MSI-X Table 取 Address+Data] → [构造 MWr TLP] 
  → [TX Queue] → [Flow Control 检查] → [发出]
  
常见问题:
  1. MSI-X Table 的 BAR 映射不对 → 读 Table 拿到全 0 的 Address/Data → 中断发到了未知位置
  2. Vector Control 的 Mask 位残留 → 事件发生了但中断没生成
  3. Flow Control credit 不足 → TLP 排队发不出去 → 看起来像"中断丢失"
  4. MSI-X PBA 和 Table 共用一个 BAR → Offset 配错导致 PBA 覆盖 Table
```

## 与我相关
<!-- TODO: 填写你实际工作中遇到的中断相关问题 -->
- 在当前大多是的PCIe互连实现中，不仅有EP给RC发中断的需求，也有RC给EP发中断的需求，在软件视角来看，只有1对1的互连情况下，EP和RC的身份区分是模糊的，只有在初始化枚举阶段才有区别，正常建链之后就没什么区别了，那么RC给EP如何发送中断？
- 在XP的车规SOC芯片中，通过在RC和EP的IP外部增加一个GIC组件：MSI64来实现这个功能，当RC给EP发送一笔MWr请求时，从EP测和SOC的连接处判断这个请求地址是否Match了MSI64中ITS Page地址，如果命中，则将这笔MWr的内容作为中断信息，转发给对应的GIC模块来通知EP侧的CPU来处理这个消息中断

## 待验证
- DWC 的 MSI-GIC 接口 (Ch.5.4.4, p538) 是否为 ARM GIC 的专用加速通道？
- Flit Mode 下 MSI/MSI-X 是否有特殊的流控策略？（Databook Ch.3.10 提到 Scaled Flow Control）
- Gen6 Multistream 模式下中断的发送策略是否有变化？

## 相关笔记
- [[pcie-spec-ch6-system]] — MSI/MSI-X 操作模型（协议 Ch.6.1.4）
- [[pcie-spec-ch7-init-config]] — MSI/MSI-X Capability 寄存器布局（协议 Ch.7.7）
- [[pcie-spec-ch2-tlp]] — MSI/MSI-X 的本质是一次 Memory Write TLP
- [[dwc-ch3-operations]] — DWC 中断生成/接收（Databook Ch.3.9）
- [[dwc-ch4-signals]] — DWC MSI/MSI-X 信号接口（Databook Ch.4.10-4.11）
- [[dwc-ch5-amba]] — MSI-GIC 桥接（Databook Ch.5.4.4）
- [[dwc-ch11-automotive]] — 车规 FuSa 中断（Databook Ch.11）
- [[pcie-base-spec-6.0.1]] — 协议规范总索引
- [[dwc-pcie-ctl-dm-databook]] — DWC Databook 总索引
