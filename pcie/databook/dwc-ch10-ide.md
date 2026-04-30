# DWC Databook Ch.10 — IDE（p669-690）

## 一句话总结
IDE (Integrity and Data Encryption) 是 PCIe 6.0 引入的安全机制——对 TLP 进行加密和完整性保护，防止链路上的窃听和篡改。DWC 的 IDE 引擎硬件实现加解密和 MAC 校验，对上层软件透明。

## 标签
#pcie/databook #pcie/dwc-ch10

## 来源
- 文档: [[dwc-pcie-ctl-dm-databook]] Ch.10, p669-690
- 版本: 6.00a, June 2022

## 笔记

### 章节结构

| 小节 | 内容 |
|------|------|
| 10.1 IDE Overview | IDE 协议概述（AES-GCM 加密 + MAC） |
| 10.2 IDE Configuration | Stream 建立、密钥交换 |
| 10.3 IDE Hardware | DWC 的加解密引擎 |

### 跨文档桥接

- IDE 的安全模型 → Spec [[pcie-spec-ch6-system]] 安全相关章节
- IDE 的 TLP 格式变化 → Spec [[pcie-spec-ch2-tlp]] Ch.2.2.8.11（IDE Messages）

## 相关笔记
- [[dwc-pcie-ctl-dm-databook]] — Databook 总索引
- [[pcie-spec-ch2-tlp]] — IDE Messages 的 TLP 格式
