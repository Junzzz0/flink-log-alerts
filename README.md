# Flink Log Alerts · 实时日志告警系统

A local Java and Apache Flink lab that generates synthetic service logs, turns `ERROR` events into alerts, and aggregates log counts in 10-second processing-time windows. The job runs at parallelism 1 and prints the stream, alerts, and window totals to the console.

> 基于Apache Flink的纯本地实时日志告警系统 - 无需Docker/Kafka

## 📌 项目简介

这是一个实时流数据处理项目，为学习流数据处理技术而设计。


## 🎯 学习目标

通过本项目，你将掌握：

1. **流数据处理基础**
   - 理解流数据与批数据的区别
   - 掌握Flink的基本编程模型

2. **核心技术**
   - 自定义数据源（Source）
   - 数据转换（Filter、Map）
   - 窗口操作（Tumbling Window）
   - 数据输出（Sink）

3. **实际应用**
   - 实时日志监控
   - 异常告警
   - 统计分析

## 🚀 快速开始

### 前置要求

- JDK 11 或更高版本
- Maven 3.6 或更高版本

### 运行方式

#### 方式一：脚本运行（推荐）

```cmd
双击运行：scripts\run-simple.bat
```

#### 方式二：Maven命令

```bash
# 1. 设置环境变量（重要！解决Java模块访问问题）
set MAVEN_OPTS=--add-opens=java.base/java.lang=ALL-UNNAMED --add-opens=java.base/java.util=ALL-UNNAMED

# 2. 清理并编译
mvn clean compile

# 3. 运行程序
mvn exec:java -Dexec.mainClass="com.logalert.SimpleLogAlertSystem"
```

### 预期输出

程序运行后，控制台会显示三种信息：

```
【日志】: [2024-11-09 10:30:15] [INFO] [UserService] 用户登录成功
【日志】: [2024-11-09 10:30:17] [ERROR] [OrderService] 数据库连接超时
【告警】: 🚨 [2024-11-09 10:30:17] [HIGH] 检测到ERROR日志: 数据库连接超时 (来源: OrderService)
【统计】: [统计] 过去10秒: 总日志=8, ERROR=2
```

## 📂 项目结构

```
数据流/
├── src/main/java/com/logalert/
│   ├── SimpleLogAlertSystem.java    # 主程序（包含数据源和处理逻辑）
│   └── model/
│       ├── LogEntry.java            # 日志数据模型
│       └── Alert.java               # 告警数据模型
├── scripts/
│   └── run-simple.bat               # Windows启动脚本
├── pom.xml                          # Maven配置文件
├── README.md                        # 本文件
└── 运行说明.txt                     # 详细运行说明
```

## 🔧 核心代码解析

### 1. 创建执行环境

```java
StreamExecutionEnvironment env = StreamExecutionEnvironment.getExecutionEnvironment();
```

### 2. 添加数据源

```java
DataStream<LogEntry> logStream = env.addSource(new LogDataSource());
```

在内存中生成模拟日志，每1-2秒产生一条日志。

### 3. 过滤和转换

```java
DataStream<Alert> alertStream = logStream
    .filter(log -> "ERROR".equals(log.getLevel()))  // 只保留ERROR日志
    .map(log -> new Alert(...));                     // 转换为告警对象
```

### 4. 窗口统计

```java
logStream
    .windowAll(TumblingProcessingTimeWindows.of(Time.seconds(10)))  // 10秒滚动窗口
    .apply((window, logs, out) -> {
        // 统计逻辑
    });
```

## 📊 核心概念

### 数据流（DataStream）

Flink中的核心抽象，代表持续不断的数据流。

### 滚动窗口（Tumbling Window）

将数据流按固定时间切分成不重叠的窗口：

```
时间轴: ----[0-10s]----[10-20s]----[20-30s]----
```

每个窗口独立计算，窗口关闭后输出结果。

### 算子（Operator）

- **Filter**: 过滤数据
- **Map**: 转换数据
- **WindowAll**: 全局窗口操作

## 🎓 进阶学习

### 修改建议

1. **调整日志生成速度**
   - 修改 `Thread.sleep(1000 + random.nextInt(1000))` 中的时间

2. **修改窗口大小**
   - 将 `Time.seconds(10)` 改为其他值

3. **添加更多过滤条件**
   ```java
   .filter(log -> "ERROR".equals(log.getLevel()) && 
                  "UserService".equals(log.getService()))
   ```

4. **按服务分组统计**
   ```java
   logStream
       .keyBy(LogEntry::getService)
       .window(TumblingProcessingTimeWindows.of(Time.seconds(10)))
       .sum(...)
   ```

## 📚 学习资源

- [Apache Flink 官方文档](https://flink.apache.org/zh/)
- [Flink DataStream API](https://nightlies.apache.org/flink/flink-docs-stable/docs/dev/datastream/overview/)

## 📝 学习报告建议

根据自学要求，建议撰写以下内容的学习报告：

1. **实验背景与目标**
2. **流数据处理核心概念**（流vs批、窗口、算子等）
3. **系统架构设计**（数据流图）
4. **代码实现与分析**
5. **运行结果与观察**
6. **遇到的问题与解决方案**
7. **总结与收获**

## 📄 许可证

本项目仅用于教学和学习目的。

---

**祝学习顺利！有问题欢迎交流。** 🎉
