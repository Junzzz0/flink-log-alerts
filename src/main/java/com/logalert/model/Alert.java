package com.logalert.model;

import java.io.Serializable;

/**
 * 告警实体类
 */
public class Alert implements Serializable {
    
    private static final long serialVersionUID = 1L;

    private String timestamp;  // 告警时间
    private String level;      // 告警级别: LOW, MEDIUM, HIGH, CRITICAL
    private String message;    // 告警消息
    private String source;     // 告警来源（服务名）

    public Alert() {}

    public Alert(String timestamp, String level, String message, String source) {
        this.timestamp = timestamp;
        this.level = level;
        this.message = message;
        this.source = source;
    }

    // Getter and Setter methods
    public String getTimestamp() { return timestamp; }
    public void setTimestamp(String timestamp) { this.timestamp = timestamp; }

    public String getLevel() { return level; }
    public void setLevel(String level) { this.level = level; }

    public String getMessage() { return message; }
    public void setMessage(String message) { this.message = message; }

    public String getSource() { return source; }
    public void setSource(String source) { this.source = source; }

    @Override
    public String toString() {
        return String.format("🚨 [%s] [%s] %s (来源: %s)", 
            timestamp, level, message, source);
    }
}
