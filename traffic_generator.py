#!/usr/bin/env python3

import threading
import time
import random
import json
from datetime import datetime

class TrafficGenerator:
    def __init__(self, num_nodes=400):
        self.num_nodes = num_nodes
        self.traffic_threads = []
        self.running = False
        
    def start_traffic(self):
        """Start traffic generation"""
        self.running = True
        
        patterns = [
            self.periodic_sensor_data,
            self.burst_traffic,
            self.critical_alerts
        ]
        
        for pattern in patterns:
            thread = threading.Thread(target=pattern)
            thread.daemon = True
            thread.start()
            self.traffic_threads.append(thread)
        
        print("Traffic generation started")
    
    def stop_traffic(self):
        """Stop traffic generation"""
        self.running = False
        for thread in self.traffic_threads:
            thread.join(timeout=5)
        
        print("Traffic generation stopped")
    
    def periodic_sensor_data(self):
        """Simulate periodic sensor data"""
        while self.running:
            src = random.randint(1, self.num_nodes)
            dst = random.randint(1, self.num_nodes)
            if src != dst:
                # Simulate traffic
                pass
            time.sleep(random.uniform(0.5, 2.0))
    
    def burst_traffic(self):
        """Simulate burst traffic"""
        while self.running:
            time.sleep(random.uniform(10, 30))
            burst_size = random.randint(5, 20)
            for _ in range(burst_size):
                src = random.randint(1, self.num_nodes)
                dst = random.randint(1, self.num_nodes)
                if src != dst:
                    # Simulate traffic
                    pass
    
    def critical_alerts(self):
        """Simulate critical alerts"""
        while self.running:
            time.sleep(random.uniform(15, 45))
            src = random.randint(1, 50)
            dst = random.randint(1, self.num_nodes)
            # Simulate critical traffic
            pass

if __name__ == '__main__':
    generator = TrafficGenerator(num_nodes=50)
    generator.start_traffic()
    time.sleep(30)
    generator.stop_traffic()