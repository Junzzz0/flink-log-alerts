package com.logalert;

import com.logalert.model.LogEntry;
import com.logalert.model.Alert;
import org.apache.flink.api.common.functions.FilterFunction;
import org.apache.flink.api.common.functions.MapFunction;
import org.apache.flink.streaming.api.datastream.DataStream;
import org.apache.flink.streaming.api.environment.StreamExecutionEnvironment;
import org.apache.flink.streaming.api.functions.source.SourceFunction;
import org.apache.flink.streaming.api.windowing.assigners.TumblingProcessingTimeWindows;
import org.apache.flink.streaming.api.windowing.time.Time;
import org.apache.flink.streaming.api.functions.windowing.AllWindowFunction;
import org.apache.flink.streaming.api.windowing.windows.TimeWindow;
import org.apache.flink.util.Collector;

import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.Random;

/**
 * 实时日志告警系统
 * 
 * 特点：
 * - 纯本地运行，无需Docker/Kafka
 * - 在内存中生成模拟日志数据
 * - 实时检测ERROR日志并告警
 * - 使用滚动窗口统计日志量
 * 
 * 学习要点：
 * 1. Flink数据流处理
 * 2. 自定义数据源
 * 3. 过滤和转换操作
 * 4. 窗口聚合
 */
public class SimpleLogAlertSystem {

    public static void main(String[] args) throws Exception {
        // 1. 创建流执行环境
        final StreamExecutionEnvironment env = StreamExecutionEnvironment.getExecutionEnvironment();
        env.setParallelism(1); // 简化：使用单并行度
        
        System.out.println("========================================");
        System.out.println("    实时日志告警系统启动中...");
        System.out.println("========================================\n");
        
        // 2. 添加自定义数据源（在内存中生成日志）
        DataStream<LogEntry> logStream = env.addSource(new LogDataSource())
                .name("模拟日志数据源");
        
        // 3. 过滤ERROR级别日志并转换为告警
        DataStream<Alert> alertStream = logStream
                .filter(new FilterFunction<LogEntry>() {
                    @Override
                    public boolean filter(LogEntry log) {
                        return "ERROR".equals(log.getLevel());
                    }
                })
                .map(new MapFunction<LogEntry, Alert>() {
                    @Override
                    public Alert map(LogEntry log) {
                        Alert alert = new Alert();
                        alert.setTimestamp(log.getTimestamp());
                        alert.setLevel("HIGH");
                        alert.setMessage("检测到ERROR日志: " + log.getMessage());
                        alert.setSource(log.getService());
                        return alert;
                    }
                })
                .name("错误日志告警");
        
        // 4. 使用滚动窗口统计每10秒的日志数量
        DataStream<String> statsStream = logStream
                .windowAll(TumblingProcessingTimeWindows.of(Time.seconds(10)))
                .apply(new AllWindowFunction<LogEntry, String, TimeWindow>() {
                    @Override
                    public void apply(TimeWindow window, Iterable<LogEntry> logs, Collector<String> out) {
                        int count = 0;
                        int errorCount = 0;
                        for (LogEntry log : logs) {
                            count++;
                            if ("ERROR".equals(log.getLevel())) {
                                errorCount++;
                            }
                        }
                        String stats = String.format("[统计] 过去10秒: 总日志=%d, ERROR=%d", 
                                count, errorCount);
                        out.collect(stats);
                    }
                })
                .name("窗口统计");
        
        // 5. 输出结果到控制台
        logStream.print("【日志】");
        alertStream.print("【告警】");
        statsStream.print("【统计】");
        
        // 6. 执行任务
        System.out.println("开始处理日志流...\n");
        env.execute("实时日志告警系统");
    }
    
    /**
     * 自定义数据源 - 在内存中生成模拟日志数据
     */
    static class LogDataSource implements SourceFunction<LogEntry> {
        private volatile boolean running = true;
        private final Random random = new Random();
        private final String[] services = {"UserService", "OrderService", "PaymentService", "NotificationService"};
        private final String[] levels = {"INFO", "INFO", "INFO", "WARN", "ERROR"}; // INFO占比更高
        private final String[] messages = {
            "用户登录成功",
            "订单创建完成",
            "支付处理中",
            "数据库连接超时",
            "空指针异常",
            "网络请求失败",
            "缓存更新成功",
            "消息发送完成",
            "系统资源不足",
            "服务响应正常"
        };
        
        @Override
        public void run(SourceContext<LogEntry> ctx) throws Exception {
            DateTimeFormatter formatter = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss");
            int logId = 1;
            
            while (running) {
                LogEntry log = new LogEntry();
                log.setTimestamp(LocalDateTime.now().format(formatter));
                log.setLevel(levels[random.nextInt(levels.length)]);
                log.setService(services[random.nextInt(services.length)]);
                log.setMessage(messages[random.nextInt(messages.length)]);
                log.setLogId("LOG-" + String.format("%05d", logId++));
                
                ctx.collect(log);
                
                // 每隔1-2秒生成一条日志
                Thread.sleep(1000 + random.nextInt(1000));
            }
        }
        
        @Override
        public void cancel() {
            running = false;
        }
    }
}

