package com.logalert.model;

import java.io.Serializable;

/**
 * 日志实体类
 */
public class LogEntry implements Serializable {
    
    private static final long serialVersionUID = 1L;

    private String timestamp;  // 日志时间戳
    private String level;      // 日志级别: INFO, WARN, ERROR
    private String service;    // 服务名称
    private String message;    // 日志消息内容
    private String logId;      // 日志ID

    public LogEntry() {}

    public LogEntry(String timestamp, String level, String service, String message, String logId) {
        this.timestamp = timestamp;
        this.level = level;
        this.service = service;
        this.message = message;
        this.logId = logId;
    }

    // Getter and Setter methods
    public String getTimestamp() { return timestamp; }
    public void setTimestamp(String timestamp) { this.timestamp = timestamp; }

    public String getLevel() { return level; }
    public void setLevel(String level) { this.level = level; }

    public String getService() { return service; }
    public void setService(String service) { this.service = service; }

    public String getMessage() { return message; }
    public void setMessage(String message) { this.message = message; }

    public String getLogId() { return logId; }
    public void setLogId(String logId) { this.logId = logId; }

    @Override
    public String toString() {
        return String.format("[%s] [%s] [%s] %s", 
            timestamp, level, service, message);
    }
}
