# DWC Databook Ch.12 — Embedded Endpoint（p699-704）

## 一句话总结
Embedded Endpoint 模式允许 DWC 的 Switch Downstream Port (DSP) 集成一个内部 Endpoint——不需要物理链路，在芯片内部用逻辑桥模拟 EP，用于 SoC 内部模块挂载到 PCIe 树。

## 标签
#pcie/databook #pcie/dwc-ch12

## 来源
- 文档: [[dwc-pcie-ctl-dm-databook]] Ch.12, p699-704
- 版本: 6.00a, June 2022

## 笔记

- 和 RCiEP（Spec Ch.1.3.2.3 [[pcie-spec-ch1-intro]]）类似但有区别：
  - RCiEP：集成在 RC 内部，不需要物理链路
  - Embedded EP：集成在 Switch DSP 内部，挂载 Switch 下的一个 Port
- 用于芯片内部互联——不需要外接物理设备，直接在内部逻辑绑定

## 相关笔记
- [[dwc-pcie-ctl-dm-databook]] — Databook 总索引
- [[pcie-spec-ch1-intro]] — Spec 中的 RCiEP 和拓扑定义
