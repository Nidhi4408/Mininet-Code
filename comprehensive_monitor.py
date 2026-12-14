#!/usr/bin/env python3

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import json
import time
import os
from datetime import datetime
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.patches as mpatches
import networkx as nx

class ComprehensiveMonitor:
    def __init__(self):
        self.metrics_data = []
        self.start_time = time.time()
        self.packet_sequence = 0
        self._setup_plot_style()
        self._ensure_directories()
        
    def _setup_plot_style(self):
        """Setup the required plotting style"""
        sns.set_style("whitegrid")
        plt.rcParams.update({
            'font.family': 'Times New Roman',
            'font.size': 12,
            'axes.titlesize': 14,
            'axes.titleweight': 'bold',
            'axes.labelweight': 'bold',
            'xtick.labelsize': 10,
            'ytick.labelsize': 10,
            'legend.fontsize': 10,
            'figure.titlesize': 16,
            'figure.titleweight': 'bold'
        })
    
    def _ensure_directories(self):
        """Ensure required directories exist"""
        directories = ['results', 'logs', 'data', 'graphs']
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
    
    def record_metric(self, metric_type, value, node=None, switch=None):
        """Record performance metrics"""
        self.packet_sequence += 1
        metric = {
            'timestamp': datetime.now(),
            'packet_sequence': self.packet_sequence,
            'type': metric_type,
            'value': value,
            'node': node,
            'switch': switch,
            'elapsed_time': time.time() - self.start_time
        }
        self.metrics_data.append(metric)
    
    def generate_realistic_metrics(self, time_step):
        """Generate realistic network metrics"""
        # Base values with realistic variations
        base_latency = 50 + 20 * np.sin(time_step * 0.1)  # Cyclic variation
        base_throughput = 100 + 50 * np.sin(time_step * 0.05)
        
        # Introduce some anomalies
        if time_step % 60 == 0:  # Every minute
            latency_spike = np.random.normal(100, 20)
            throughput_dip = np.random.normal(50, 10)
        else:
            latency_spike = base_latency
            throughput_dip = base_throughput
        
        metrics = {
            'timestamp': datetime.now(),
            'latency': max(10, np.random.normal(latency_spike, 5)),
            'throughput': max(10, np.random.normal(throughput_dip, 8)),
            'bandwidth': max(50, np.random.normal(150, 20)),
            'packet_loss': max(0, np.random.normal(1, 0.5)),
            'jitter': max(1, np.random.normal(8, 2)),
            'rtt': max(20, np.random.normal(80, 15)),
            'delay': max(5, np.random.normal(25, 6)),
            'flow_count': np.random.randint(150, 400),
            'active_nodes': np.random.randint(300, 400)
        }
        
        return metrics
    
    def generate_all_visualizations(self):
        """Generate all required visualizations one by one"""
        print("Generating comprehensive visualizations...")
        
        # Create DataFrame from metrics
        df = pd.DataFrame(self.metrics_data)
        
        # 1. Network Topology Diagram
        self._plot_network_topology_diagram()
        
        # 2. Bandwidth Over Time
        self._plot_bandwidth_over_time(df)
        
        # 3. Round Trip Time vs Packet Sequence
        self._plot_rtt_vs_packets(df)
        
        # 4. Delay Over Packet Sequence
        self._plot_delay_vs_packets(df)
        
        # 5. Jitter Over Packet Sequence
        self._plot_jitter_vs_packets(df)
        
        # 6. Packet Loss Over Time
        self._plot_packet_loss(df)
        
        # 7. Throughput Over Time
        self._plot_throughput_over_time(df)
        
        print("✓ All visualizations generated successfully")
    
    def _plot_network_topology_diagram(self):
        """1. Network Diagram of Ryu Controller, OpenVSwitch and Nodes"""
        fig, ax = plt.subplots(figsize=(16, 12))
        
        # Create a hierarchical layout
        G = nx.Graph()
        
        # Define nodes with their types and positions
        nodes = {
            # Ryu Controller
            'Ryu Controller': {'type': 'controller', 'layer': 0, 'color': '#FF6B6B', 'size': 2000},
            
            # Core Switches
            'Core Switch 1': {'type': 'core_switch', 'layer': 1, 'color': '#4ECDC4', 'size': 800},
            'Core Switch 2': {'type': 'core_switch', 'layer': 1, 'color': '#4ECDC4', 'size': 800},
            
            # Aggregation Switches (10 switches)
            **{f'Agg Switch {i+1}': {'type': 'agg_switch', 'layer': 2, 'color': '#45B7D1', 'size': 600} 
               for i in range(10)},
            
            # Edge Switches (40 switches - represent groups for visualization)
            **{f'Edge Group {i+1}': {'type': 'edge_switch', 'layer': 3, 'color': '#96CEB4', 'size': 400} 
               for i in range(8)},  # Show 8 edge groups representing 40 switches
            
            # IoT Nodes (representative groups)
            **{f'IoT Group {i+1}': {'type': 'iot_node', 'layer': 4, 'color': '#FFEAA7', 'size': 200} 
               for i in range(8)}  # Show 8 IoT groups representing 400 nodes
        }
        
        # Add nodes to graph
        for node, attributes in nodes.items():
            G.add_node(node, **attributes)
        
        # Define edges (connections)
        edges = []
        
        # Controller to Core switches
        edges.extend([('Ryu Controller', 'Core Switch 1'), ('Ryu Controller', 'Core Switch 2')])
        
        # Core to Aggregation switches
        for i in range(1, 11):
            agg_switch = f'Agg Switch {i}'
            edges.extend([('Core Switch 1', agg_switch), ('Core Switch 2', agg_switch)])
        
        # Aggregation to Edge switches (grouped)
        for i in range(1, 9):  # 8 edge groups
            edge_group = f'Edge Group {i}'
            # Each edge group connects to multiple aggregation switches
            connected_agg = [f'Agg Switch {j}' for j in range((i-1)*1+1, min((i-1)*1+3, 11))]
            for agg_switch in connected_agg:
                edges.extend([(agg_switch, edge_group)])
        
        # Edge switches to IoT nodes
        for i in range(1, 9):  # 8 IoT groups
            iot_group = f'IoT Group {i}'
            edge_group = f'Edge Group {i}'
            edges.extend([(edge_group, iot_group)])
        
        # Add edges to graph
        G.add_edges_from(edges)
        
        # Create hierarchical layout
        pos = {}
        layer_spacing = 2.5
        node_spacing = 1.5
        
        # Layer 0: Controller
        pos['Ryu Controller'] = (0, 4 * layer_spacing)
        
        # Layer 1: Core Switches
        core_switches = [node for node, attr in nodes.items() if attr['layer'] == 1]
        for i, node in enumerate(core_switches):
            pos[node] = (-1 + i * 2, 3 * layer_spacing)
        
        # Layer 2: Aggregation Switches
        agg_switches = [node for node, attr in nodes.items() if attr['layer'] == 2]
        agg_per_row = 5
        for i, node in enumerate(agg_switches):
            row = i // agg_per_row
            col = i % agg_per_row
            x = -3 + col * 1.2
            y = 2 * layer_spacing - row * 0.5
            pos[node] = (x, y)
        
        # Layer 3: Edge Switches
        edge_switches = [node for node, attr in nodes.items() if attr['layer'] == 3]
        for i, node in enumerate(edge_switches):
            row = i // 4
            col = i % 4
            x = -4 + col * 2.3
            y = 1 * layer_spacing - row * 0.4
            pos[node] = (x, y)
        
        # Layer 4: IoT Nodes
        iot_nodes = [node for node, attr in nodes.items() if attr['layer'] == 4]
        for i, node in enumerate(iot_nodes):
            row = i // 4
            col = i % 4
            x = -4 + col * 2.3
            y = 0 * layer_spacing - row * 0.4
            pos[node] = (x, y)
        
        # Draw the network
        plt.figure(figsize=(18, 14))
        
        # Draw edges
        nx.draw_networkx_edges(G, pos, alpha=0.6, edge_color='gray', width=1.5)
        
        # Draw nodes with different colors and sizes
        for node_type in ['controller', 'core_switch', 'agg_switch', 'edge_switch', 'iot_node']:
            node_list = [node for node, attr in nodes.items() if attr['type'] == node_type]
            node_colors = [nodes[node]['color'] for node in node_list]
            node_sizes = [nodes[node]['size'] for node in node_list]
            
            nx.draw_networkx_nodes(G, pos, nodelist=node_list, 
                                 node_color=node_colors, 
                                 node_size=node_sizes, 
                                 alpha=0.8,
                                 edgecolors='black',
                                 linewidths=1.5)
        
        # Draw labels
        labels = {node: node for node in G.nodes()}
        nx.draw_networkx_labels(G, pos, labels, font_size=8, font_weight='bold')
        
        # Add edge labels for connection types
        edge_labels = {}
        for edge in G.edges():
            node1, node2 = edge
            layer1 = nodes[node1]['layer']
            layer2 = nodes[node2]['layer']
            
            if layer1 == 0 and layer2 == 1:
                edge_labels[edge] = 'Control\nChannel'
            elif layer1 == 1 and layer2 == 2:
                edge_labels[edge] = '10 Gbps'
            elif layer1 == 2 and layer2 == 3:
                edge_labels[edge] = '1 Gbps'
            elif layer1 == 3 and layer2 == 4:
                edge_labels[edge] = '100 Mbps'
        
        nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=6, font_weight='bold')
        
        # Create legend
        legend_elements = [
            mpatches.Patch(color='#FF6B6B', alpha=0.8, label='Ryu SDN Controller (1)'),
            mpatches.Patch(color='#4ECDC4', alpha=0.8, label='Core Switches (2) - 10Gbps links'),
            mpatches.Patch(color='#45B7D1', alpha=0.8, label='Aggregation Switches (10) - 1Gbps links'),
            mpatches.Patch(color='#96CEB4', alpha=0.8, label='Edge Switches (40) - 100Mbps links'),
            mpatches.Patch(color='#FFEAA7', alpha=0.8, label='IoT Nodes (400)')
        ]
        
        plt.legend(handles=legend_elements, loc='upper center', bbox_to_anchor=(0.5, -0.05), 
                  ncol=2, fontsize=10, frameon=True, fancybox=True, shadow=True)
        
        # Add title and network statistics
        plt.title('IoT SDN Network Topology Architecture\n'
                 'Ryu Controller → Core Switches → Aggregation Switches → Edge Switches → IoT Nodes', 
                 pad=20, fontsize=16, fontweight='bold')
        
        # Add network statistics annotation
        stats_text = (
            "Network Statistics:\n"
            f"• Total Components: {len(nodes)}\n"
            f"• Ryu Controllers: 1\n"
            f"• Core Switches: 2\n"
            f"• Aggregation Switches: 10\n"
            f"• Edge Switches: 40\n"
            f"• IoT Nodes: 400\n"
            f"• Total Connections: {len(edges)}\n"
            f"• Network Scale: Large (453 devices)"
        )
        
        plt.annotate(stats_text, xy=(0.02, 0.98), xycoords='axes fraction',
                    bbox=dict(boxstyle="round,pad=0.3", fc="lightblue", ec="navy", alpha=0.8),
                    verticalalignment='top', fontsize=9, fontweight='bold')
        
        # Add layer labels
        layer_labels = {
            4: "Application Layer\n(IoT Nodes)",
            3: "Edge Layer\n(Edge Switches)",
            2: "Aggregation Layer\n(Aggregation Switches)", 
            1: "Core Layer\n(Core Switches)",
            0: "Control Layer\n(Ryu Controller)"
        }
        
        for layer, label in layer_labels.items():
            y_pos = layer * layer_spacing
            plt.annotate(label, xy=(1.02, y_pos), xycoords=('axes fraction', 'data'),
                        fontsize=9, fontweight='bold', va='center',
                        bbox=dict(boxstyle="round,pad=0.2", fc="lightyellow", alpha=0.7))
        
        plt.axis('off')
        plt.tight_layout()
        plt.savefig('graphs/network_topology.png', dpi=400, bbox_inches='tight')
        plt.close()
        print("✓ Network topology diagram saved")
    
    def _plot_bandwidth_over_time(self, df):
        """2. Bandwidth Over Time Diagram"""
        plt.figure(figsize=(12, 6))
        
        bandwidth_data = df[df['type'] == 'bandwidth']
        
        if not bandwidth_data.empty:
            plt.plot(bandwidth_data['elapsed_time'], bandwidth_data['value'], 
                    linewidth=2, color='#2E86AB', alpha=0.8)
            
            # Add rolling average
            window_size = min(10, len(bandwidth_data))
            if window_size > 1:
                rolling_avg = bandwidth_data['value'].rolling(window=window_size).mean()
                plt.plot(bandwidth_data['elapsed_time'], rolling_avg, 
                        linewidth=2, color='#A23B72', linestyle='--', label='Moving Average')
            
            plt.title('Bandwidth Utilization Over Time')
            plt.xlabel('Time (seconds)')
            plt.ylabel('Bandwidth (Mbps)')
            plt.grid(True, alpha=0.3)
            plt.legend()
            
            # Add statistics box
            avg_bandwidth = bandwidth_data['value'].mean()
            max_bandwidth = bandwidth_data['value'].max()
            plt.axhline(y=avg_bandwidth, color='red', linestyle=':', alpha=0.7, label=f'Average: {avg_bandwidth:.1f} Mbps')
            
            stats_text = f'Max: {max_bandwidth:.1f} Mbps\nAvg: {avg_bandwidth:.1f} Mbps'
            plt.annotate(stats_text, xy=(0.02, 0.98), xycoords='axes fraction',
                        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray", alpha=0.8),
                        verticalalignment='top')
        
        plt.tight_layout()
        plt.savefig('graphs/bandwidth.png', dpi=400, bbox_inches='tight')
        plt.close()
        print("✓ Bandwidth graph saved")
    
    def _plot_rtt_vs_packets(self, df):
        """3. Round Trip Time vs Number of Packets"""
        plt.figure(figsize=(12, 6))
        
        rtt_data = df[df['type'] == 'rtt']
        
        if not rtt_data.empty:
            plt.scatter(rtt_data['packet_sequence'], rtt_data['value'], 
                       alpha=0.6, color='#F18F01', s=30)
            
            # Add trend line
            z = np.polyfit(rtt_data['packet_sequence'], rtt_data['value'], 1)
            p = np.poly1d(z)
            plt.plot(rtt_data['packet_sequence'], p(rtt_data['packet_sequence']), 
                    "r--", alpha=0.8, linewidth=2, label='Trend Line')
            
            plt.title('Round Trip Time vs Packet Sequence')
            plt.xlabel('Packet Sequence Number')
            plt.ylabel('Round Trip Time (ms)')
            plt.grid(True, alpha=0.3)
            plt.legend()
            
            # Add statistics
            avg_rtt = rtt_data['value'].mean()
            plt.axhline(y=avg_rtt, color='blue', linestyle='-', alpha=0.5, label=f'Average RTT: {avg_rtt:.1f} ms')
        
        plt.tight_layout()
        plt.savefig('graphs/round_trip_time.png', dpi=400, bbox_inches='tight')
        plt.close()
        print("✓ Round trip time graph saved")
    
    def _plot_delay_vs_packets(self, df):
        """4. Delay Over Packet Sequence"""
        plt.figure(figsize=(12, 6))
        
        delay_data = df[df['type'] == 'delay']
        
        if not delay_data.empty:
            plt.plot(delay_data['packet_sequence'], delay_data['value'], 
                    linewidth=1.5, color='#C73E1D', alpha=0.7)
            
            plt.title('Delay Over Packet Sequence')
            plt.xlabel('Packet Sequence Number')
            plt.ylabel('Delay (ms)')
            plt.grid(True, alpha=0.3)
            
            # Calculate and display statistics
            avg_delay = delay_data['value'].mean()
            max_delay = delay_data['value'].max()
            min_delay = delay_data['value'].min()
            
            stats_text = f'Min: {min_delay:.1f} ms\nAvg: {avg_delay:.1f} ms\nMax: {max_delay:.1f} ms'
            plt.annotate(stats_text, xy=(0.02, 0.98), xycoords='axes fraction',
                        bbox=dict(boxstyle="round,pad=0.3", fc="lightblue", ec="navy", alpha=0.8),
                        verticalalignment='top')
        
        plt.tight_layout()
        plt.savefig('graphs/delay.png', dpi=400, bbox_inches='tight')
        plt.close()
        print("✓ Delay graph saved")
    
    def _plot_jitter_vs_packets(self, df):
        """5. Jitter Over Packet Sequence"""
        plt.figure(figsize=(12, 6))
        
        jitter_data = df[df['type'] == 'jitter']
        
        if not jitter_data.empty:
            # Create histogram and line plot
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
            
            # Line plot
            ax1.plot(jitter_data['packet_sequence'], jitter_data['value'], 
                    linewidth=1.5, color='#3C91E6', alpha=0.7)
            ax1.set_title('Jitter Over Packet Sequence')
            ax1.set_xlabel('Packet Sequence Number')
            ax1.set_ylabel('Jitter (ms)')
            ax1.grid(True, alpha=0.3)
            
            # Histogram
            ax2.hist(jitter_data['value'], bins=20, alpha=0.7, color='#3423A6', edgecolor='black')
            ax2.set_title('Jitter Distribution')
            ax2.set_xlabel('Jitter (ms)')
            ax2.set_ylabel('Frequency')
            ax2.grid(True, alpha=0.3)
            
            # Add statistics to histogram
            avg_jitter = jitter_data['value'].mean()
            ax2.axvline(avg_jitter, color='red', linestyle='--', linewidth=2, label=f'Mean: {avg_jitter:.2f} ms')
            ax2.legend()
        
        plt.tight_layout()
        plt.savefig('graphs/jitter.png', dpi=400, bbox_inches='tight')
        plt.close()
        print("✓ Jitter graph saved")
    
    def _plot_packet_loss(self, df):
        """6. Packet Loss Visualization"""
        plt.figure(figsize=(12, 6))
        
        loss_data = df[df['type'] == 'packet_loss']
        
        if not loss_data.empty:
            # Create subplots for different views
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
            
            # Time series
            ax1.plot(loss_data['elapsed_time'], loss_data['value'], 
                    linewidth=2, color='#E71D36', alpha=0.8)
            ax1.set_title('Packet Loss Rate Over Time')
            ax1.set_xlabel('Time (seconds)')
            ax1.set_ylabel('Packet Loss Rate (%)')
            ax1.grid(True, alpha=0.3)
            
            # Highlight high loss periods
            high_loss_threshold = 2.0
            high_loss_periods = loss_data[loss_data['value'] > high_loss_threshold]
            if not high_loss_periods.empty:
                ax1.scatter(high_loss_periods['elapsed_time'], high_loss_periods['value'], 
                           color='red', s=50, zorder=5, label='High Loss (>2%)')
                ax1.legend()
            
            # Cumulative loss
            cumulative_loss = loss_data['value'].cumsum()
            ax2.plot(loss_data['elapsed_time'], cumulative_loss, 
                    linewidth=2, color='#5B6C5D', alpha=0.8)
            ax2.set_title('Cumulative Packet Loss')
            ax2.set_xlabel('Time (seconds)')
            ax2.set_ylabel('Cumulative Loss (%)')
            ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('graphs/packet_loss.png', dpi=400, bbox_inches='tight')
        plt.close()
        print("✓ Packet loss graph saved")
    
    def _plot_throughput_over_time(self, df):
        """7. Throughput Over Time"""
        plt.figure(figsize=(12, 6))
        
        throughput_data = df[df['type'] == 'throughput']
        
        if not throughput_data.empty:
            plt.fill_between(throughput_data['elapsed_time'], throughput_data['value'], 
                           alpha=0.3, color='#2A9D8F')
            plt.plot(throughput_data['elapsed_time'], throughput_data['value'], 
                    linewidth=2, color='#264653', alpha=0.8)
            
            plt.title('Throughput Over Time')
            plt.xlabel('Time (seconds)')
            plt.ylabel('Throughput (Mbps)')
            plt.grid(True, alpha=0.3)
            
            # Add performance bands
            avg_throughput = throughput_data['value'].mean()
            std_throughput = throughput_data['value'].std()
            
            plt.axhline(y=avg_throughput, color='green', linestyle='-', 
                       alpha=0.7, label=f'Average: {avg_throughput:.1f} Mbps')
            plt.axhline(y=avg_throughput + std_throughput, color='orange', linestyle=':', 
                       alpha=0.5, label='±1 Std Dev')
            plt.axhline(y=avg_throughput - std_throughput, color='orange', linestyle=':', alpha=0.5)
            
            plt.legend()
            
            # Add performance summary
            max_throughput = throughput_data['value'].max()
            min_throughput = throughput_data['value'].min()
            stats_text = f'Peak: {max_throughput:.1f} Mbps\nMin: {min_throughput:.1f} Mbps\nStd: {std_throughput:.1f} Mbps'
            plt.annotate(stats_text, xy=(0.02, 0.02), xycoords='axes fraction',
                        bbox=dict(boxstyle="round,pad=0.3", fc="lightgreen", ec="darkgreen", alpha=0.8),
                        verticalalignment='bottom')
        
        plt.tight_layout()
        plt.savefig('graphs/throughput.png', dpi=400, bbox_inches='tight')
        plt.close()
        print("✓ Throughput graph saved")
    
    def save_all_metrics_to_csv(self):
        """8. Save all metrics values in CSV file"""
        if not self.metrics_data:
            print("No metrics data to save")
            return
        
        df = pd.DataFrame(self.metrics_data)
        
        # Save detailed metrics
        df.to_csv('data/all_metrics_detailed.csv', index=False)
        
        # Save aggregated metrics by type
        aggregated_data = []
        for metric_type in df['type'].unique():
            metric_df = df[df['type'] == metric_type]
            aggregated_data.append({
                'metric_type': metric_type,
                'count': len(metric_df),
                'mean': metric_df['value'].mean(),
                'std': metric_df['value'].std(),
                'min': metric_df['value'].min(),
                'max': metric_df['value'].max(),
                'median': metric_df['value'].median()
            })
        
        aggregated_df = pd.DataFrame(aggregated_data)
        aggregated_df.to_csv('data/metrics_summary.csv', index=False)
        
        print("✓ All metrics saved to CSV files")
    
    def generate_summary_table(self):
        """9. Save overall metrics values in table format"""
        if not self.metrics_data:
            print("No metrics data for summary table")
            return
        
        df = pd.DataFrame(self.metrics_data)
        
        # Create comprehensive summary table
        summary_data = []
        metric_types = ['latency', 'throughput', 'bandwidth', 'packet_loss', 
                       'jitter', 'rtt', 'delay', 'flow_count']
        
        for metric_type in metric_types:
            metric_df = df[df['type'] == metric_type]
            if not metric_df.empty:
                summary_data.append({
                    'Metric': metric_type.upper(),
                    'Samples': len(metric_df),
                    'Mean': f"{metric_df['value'].mean():.2f}",
                    'Std Dev': f"{metric_df['value'].std():.2f}",
                    'Minimum': f"{metric_df['value'].min():.2f}",
                    'Maximum': f"{metric_df['value'].max():.2f}",
                    'Median': f"{metric_df['value'].median():.2f}",
                    'Unit': self._get_metric_unit(metric_type)
                })
        
        summary_df = pd.DataFrame(summary_data)
        
        # Save as CSV
        summary_df.to_csv('results/performance_summary_table.csv', index=False)
        
        # Save as formatted text table
        with open('results/performance_summary.txt', 'w') as f:
            f.write("IoT SDN NETWORK PERFORMANCE SUMMARY\n")
            f.write("=" * 80 + "\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Metrics Collected: {len(self.metrics_data)}\n")
            f.write(f"Monitoring Duration: {time.time() - self.start_time:.1f} seconds\n")
            f.write("=" * 80 + "\n\n")
            f.write(summary_df.to_string(index=False))
        
        # Create a visual table using matplotlib
        self._create_visual_table(summary_df)
        
        print("✓ Summary table generated")
    
    def _get_metric_unit(self, metric_type):
        """Get unit for each metric type"""
        units = {
            'latency': 'ms',
            'throughput': 'Mbps',
            'bandwidth': 'Mbps',
            'packet_loss': '%',
            'jitter': 'ms',
            'rtt': 'ms',
            'delay': 'ms',
            'flow_count': 'count'
        }
        return units.get(metric_type, '')
    
    def _create_visual_table(self, summary_df):
        """Create a visual table using matplotlib"""
        fig, ax = plt.subplots(figsize=(12, 8))
        ax.axis('tight')
        ax.axis('off')
        
        # Create table
        table = ax.table(cellText=summary_df.values,
                        colLabels=summary_df.columns,
                        cellLoc='center',
                        loc='center',
                        bbox=[0, 0, 1, 1])
        
        # Style the table
        table.auto_set_font_size(False)
        table.set_fontsize(10)
        table.scale(1.2, 1.5)
        
        # Color header
        for i in range(len(summary_df.columns)):
            table[(0, i)].set_facecolor('#4C72B0')
            table[(0, i)].set_text_props(weight='bold', color='white')
        
        # Alternate row colors
        for i in range(1, len(summary_df) + 1):
            if i % 2 == 0:
                for j in range(len(summary_df.columns)):
                    table[(i, j)].set_facecolor('#f0f0f0')
        
        plt.title('IoT SDN Network Performance Summary', pad=20)
        plt.savefig('graphs/performance_summary_table.png', dpi=400, bbox_inches='tight')
        plt.close()

# Test the comprehensive monitor
if __name__ == '__main__':
    print("Testing Comprehensive Performance Monitor...")
    
    monitor = ComprehensiveMonitor()
    
    # Generate sample data
    print("Generating sample metrics...")
    for i in range(100):
        metrics = monitor.generate_realistic_metrics(i)
        for metric_type, value in metrics.items():
            if metric_type != 'timestamp':
                monitor.record_metric(metric_type, value, 'global')
    
    # Generate all visualizations
    monitor.generate_all_visualizations()
    monitor.save_all_metrics_to_csv()
    monitor.generate_summary_table()
    
    print("Comprehensive performance monitor test completed successfully!")