#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Flink数据流程图可视化
"""



import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.lines as mlines

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

def create_dataflow_diagram():
    """创建Flink数据流程图"""
    fig, ax = plt.subplots(figsize=(14, 12))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 14)
    ax.axis('off')
    
    # 颜色方案
    color_env = '#E8F4F8'      # 浅蓝色 - 环境
    color_source = '#FFE5B4'   # 浅橙色 - 数据源
    color_stream = '#D4F1D4'   # 浅绿色 - 数据流
    color_operator = '#FFD4E5' # 浅粉色 - 算子
    color_output = '#E5E5FF'   # 浅紫色 - 输出
    
    # 1. StreamExecutionEnvironment
    box1 = FancyBboxPatch((2.5, 12), 5, 1, 
                          boxstyle="round,pad=0.1", 
                          facecolor=color_env, 
                          edgecolor='#2E86AB', 
                          linewidth=2)
    ax.add_patch(box1)
    ax.text(5, 12.5, 'StreamExecutionEnvironment\n(执行环境)', 
            ha='center', va='center', fontsize=11, weight='bold')
    
    # 箭头1 - 从环境到数据源
    arrow1 = FancyArrowPatch((5, 12), (5, 10.7),
                            arrowstyle='->', mutation_scale=25, 
                            linewidth=2.5, color='#2E86AB',
                            connectionstyle="arc3,rad=0")
    ax.add_patch(arrow1)
    
    # 2. LogDataSource
    box2 = FancyBboxPatch((2, 9.5), 6, 1.2, 
                          boxstyle="round,pad=0.1", 
                          facecolor=color_source, 
                          edgecolor='#F77F00', 
                          linewidth=2)
    ax.add_patch(box2)
    ax.text(5, 10.5, 'LogDataSource (自定义数据源)', 
            ha='center', va='center', fontsize=11, weight='bold')
    ax.text(5, 10.1, '每1-2秒生成一条LogEntry', 
            ha='center', va='center', fontsize=9)
    ax.text(5, 9.75, '包含: timestamp, level, service, message, logId', 
            ha='center', va='center', fontsize=8, style='italic')
    
    # 箭头2 - 从数据源到数据流
    arrow2 = FancyArrowPatch((5, 9.5), (5, 8.3),
                            arrowstyle='->', mutation_scale=25, 
                            linewidth=2.5, color='#F77F00',
                            connectionstyle="arc3,rad=0")
    ax.add_patch(arrow2)
    
    # 3. DataStream<LogEntry>
    box3 = FancyBboxPatch((2.5, 7.5), 5, 0.8, 
                          boxstyle="round,pad=0.1", 
                          facecolor=color_stream, 
                          edgecolor='#06A77D', 
                          linewidth=2)
    ax.add_patch(box3)
    ax.text(5, 7.9, 'DataStream<LogEntry>', 
            ha='center', va='center', fontsize=11, weight='bold')
    
    # 箭头3 - 分叉为三路（优化版）
    # 主干垂直向下
    arrow3_main = FancyArrowPatch((5, 7.5), (5, 7.0),
                                 arrowstyle='-', mutation_scale=30, 
                                 linewidth=2.5, color='#06A77D')
    ax.add_patch(arrow3_main)
    
    # 分叉水平线
    ax.plot([1.5, 8.5], [7.0, 7.0], linewidth=2.5, color='#06A77D', zorder=3)
    
    # 分叉点
    ax.plot([1.5, 5, 8.5], [7.0, 7.0, 7.0], 'o', color='#06A77D', 
            markersize=10, zorder=5)
    
    # 三条分支 - 使用圆滑的箭头
    # 左分支
    arrow3_left = FancyArrowPatch((1.5, 7.0), (1.5, 5.3),
                                 arrowstyle='->', mutation_scale=25, 
                                 linewidth=2.5, color='#06A77D',
                                 connectionstyle="arc3,rad=0")
    ax.add_patch(arrow3_left)
    
    # 中分支
    arrow3_mid = FancyArrowPatch((5, 7.0), (5, 5.3),
                                arrowstyle='->', mutation_scale=25, 
                                linewidth=2.5, color='#06A77D',
                                connectionstyle="arc3,rad=0")
    ax.add_patch(arrow3_mid)
    
    # 右分支
    arrow3_right = FancyArrowPatch((8.5, 7.0), (8.5, 5.3),
                                  arrowstyle='->', mutation_scale=25, 
                                  linewidth=2.5, color='#06A77D',
                                  connectionstyle="arc3,rad=0")
    ax.add_patch(arrow3_right)
    
    # 4a. 左路 - 直接输出
    box4a = FancyBboxPatch((0.5, 4.5), 2, 0.8, 
                           boxstyle="round,pad=0.08", 
                           facecolor=color_operator, 
                           edgecolor='#9D4EDD', 
                           linewidth=2)
    ax.add_patch(box4a)
    ax.text(1.5, 4.9, '4a. 直接输出', 
            ha='center', va='center', fontsize=10, weight='bold')
    
    box4a_detail = FancyBboxPatch((0.7, 3.3), 1.6, 0.6, 
                                  boxstyle="round,pad=0.05", 
                                  facecolor=color_output, 
                                  edgecolor='#5A189A', 
                                  linewidth=2)
    ax.add_patch(box4a_detail)
    ax.text(1.5, 3.6, 'print("【日志】")', 
            ha='center', va='center', fontsize=9)
    
    arrow4a = FancyArrowPatch((1.5, 4.5), (1.5, 3.9),
                             arrowstyle='->', mutation_scale=20, 
                             linewidth=2, color='#9D4EDD',
                             connectionstyle="arc3,rad=0")
    ax.add_patch(arrow4a)
    
    # 4b. 中路 - 过滤ERROR
    box4b1 = FancyBboxPatch((4, 4.5), 2, 0.8, 
                            boxstyle="round,pad=0.08", 
                            facecolor=color_operator, 
                            edgecolor='#9D4EDD', 
                            linewidth=2)
    ax.add_patch(box4b1)
    ax.text(5, 5, '4b. 过滤ERROR', 
            ha='center', va='center', fontsize=10, weight='bold')
    ax.text(5, 4.7, 'filter()', 
            ha='center', va='center', fontsize=8, style='italic')
    
    arrow4b1 = FancyArrowPatch((5, 4.5), (5, 3.9),
                              arrowstyle='->', mutation_scale=20, 
                              linewidth=2, color='#9D4EDD',
                              connectionstyle="arc3,rad=0")
    ax.add_patch(arrow4b1)
    
    box4b2 = FancyBboxPatch((4, 3.3), 2, 0.6, 
                            boxstyle="round,pad=0.08", 
                            facecolor=color_operator, 
                            edgecolor='#9D4EDD', 
                            linewidth=2)
    ax.add_patch(box4b2)
    ax.text(5, 3.6, 'Map转换', 
            ha='center', va='center', fontsize=9)
    
    arrow4b2 = FancyArrowPatch((5, 3.3), (5, 2.7),
                              arrowstyle='->', mutation_scale=20, 
                              linewidth=2, color='#9D4EDD',
                              connectionstyle="arc3,rad=0")
    ax.add_patch(arrow4b2)
    
    box4b3 = FancyBboxPatch((4.2, 2.1), 1.6, 0.6, 
                            boxstyle="round,pad=0.05", 
                            facecolor='#FFEBCC', 
                            edgecolor='#F77F00', 
                            linewidth=2)
    ax.add_patch(box4b3)
    ax.text(5, 2.4, 'Alert', 
            ha='center', va='center', fontsize=9, weight='bold')
    
    arrow4b3 = FancyArrowPatch((5, 2.1), (5, 1.5),
                              arrowstyle='->', mutation_scale=20, 
                              linewidth=2, color='#9D4EDD',
                              connectionstyle="arc3,rad=0")
    ax.add_patch(arrow4b3)
    
    box4b_output = FancyBboxPatch((4.2, 0.9), 1.6, 0.6, 
                                  boxstyle="round,pad=0.05", 
                                  facecolor=color_output, 
                                  edgecolor='#5A189A', 
                                  linewidth=2)
    ax.add_patch(box4b_output)
    ax.text(5, 1.2, 'print("【告警】")', 
            ha='center', va='center', fontsize=9)
    
    # 4c. 右路 - 窗口统计
    box4c1 = FancyBboxPatch((7.5, 4.5), 2, 0.8, 
                            boxstyle="round,pad=0.08", 
                            facecolor=color_operator, 
                            edgecolor='#9D4EDD', 
                            linewidth=2)
    ax.add_patch(box4c1)
    ax.text(8.5, 5, '4c. 窗口统计', 
            ha='center', va='center', fontsize=10, weight='bold')
    ax.text(8.5, 4.7, 'windowAll(10s)', 
            ha='center', va='center', fontsize=8, style='italic')
    
    arrow4c1 = FancyArrowPatch((8.5, 4.5), (8.5, 3.9),
                              arrowstyle='->', mutation_scale=20, 
                              linewidth=2, color='#9D4EDD',
                              connectionstyle="arc3,rad=0")
    ax.add_patch(arrow4c1)
    
    box4c2 = FancyBboxPatch((7.5, 3.3), 2, 0.6, 
                            boxstyle="round,pad=0.08", 
                            facecolor=color_operator, 
                            edgecolor='#9D4EDD', 
                            linewidth=2)
    ax.add_patch(box4c2)
    ax.text(8.5, 3.6, 'apply聚合', 
            ha='center', va='center', fontsize=9)
    
    arrow4c2 = FancyArrowPatch((8.5, 3.3), (8.5, 2.7),
                              arrowstyle='->', mutation_scale=20, 
                              linewidth=2, color='#9D4EDD',
                              connectionstyle="arc3,rad=0")
    ax.add_patch(arrow4c2)
    
    box4c3 = FancyBboxPatch((7.7, 2.1), 1.6, 0.6, 
                            boxstyle="round,pad=0.05", 
                            facecolor='#FFEBCC', 
                            edgecolor='#F77F00', 
                            linewidth=2)
    ax.add_patch(box4c3)
    ax.text(8.5, 2.4, 'Statistics', 
            ha='center', va='center', fontsize=9, weight='bold')
    
    arrow4c3 = FancyArrowPatch((8.5, 2.1), (8.5, 1.5),
                              arrowstyle='->', mutation_scale=20, 
                              linewidth=2, color='#9D4EDD',
                              connectionstyle="arc3,rad=0")
    ax.add_patch(arrow4c3)
    
    box4c_output = FancyBboxPatch((7.7, 0.9), 1.6, 0.6, 
                                  boxstyle="round,pad=0.05", 
                                  facecolor=color_output, 
                                  edgecolor='#5A189A', 
                                  linewidth=2)
    ax.add_patch(box4c_output)
    ax.text(8.5, 1.2, 'print("【统计】")', 
            ha='center', va='center', fontsize=9)
    
    # 添加标题
    ax.text(5, 13.5, 'Flink实时日志告警系统 - 数据流程图', 
            ha='center', va='center', fontsize=14, weight='bold')
    
    # 添加图例
    legend_elements = [
        mpatches.Patch(facecolor=color_env, edgecolor='#2E86AB', 
                      label='执行环境'),
        mpatches.Patch(facecolor=color_source, edgecolor='#F77F00', 
                      label='数据源'),
        mpatches.Patch(facecolor=color_stream, edgecolor='#06A77D', 
                      label='数据流'),
        mpatches.Patch(facecolor=color_operator, edgecolor='#9D4EDD', 
                      label='算子操作'),
        mpatches.Patch(facecolor=color_output, edgecolor='#5A189A', 
                      label='输出')
    ]
    ax.legend(handles=legend_elements, loc='upper right', 
             fontsize=9, framealpha=0.9)
    
    plt.tight_layout()
    return fig

if __name__ == '__main__':
    # 创建图表
    fig = create_dataflow_diagram()
    
    # 保存为PNG
    output_file = 'flink_dataflow_diagram.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight', 
                facecolor='white', edgecolor='none')
    print(f"✅ 数据流程图已保存到: {output_file}")
    
    # 显示图表
    plt.show()

