#!/bin/bash

echo "Setting up IoT SDN Project Environment..."

# Create directory structure
mkdir -p controllers topology traffic monitoring results logs data

# Install Python dependencies
echo "Installing Python dependencies..."
pip install ryu matplotlib pandas plotly seaborn numpy scapy eventlet msgpack-python

# Make Python scripts executable
chmod +x run_project.py
chmod +x controllers/iot_sdn_controller.py
chmod +x topology/iot_topology.py
chmod +x traffic/traffic_generator.py
chmod +x monitoring/comprehensive_monitor.py
chmod +x monitoring/comparison_analyzer.py
chmod +x run_comparison.py
chmod +x run_comparison_only.py

# Create necessary directories
mkdir -p ~/ryu-env
echo "Setup completed successfully!"
echo "You can now run: python run_project.py"