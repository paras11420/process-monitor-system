import psutil
import requests
import json
import time
import socket
import sys
import os
from datetime import datetime
import configparser
import logging

class ProcessMonitorAgent:
    def __init__(self, config_file='config.ini'):
        self.setup_logging()
        self.config = self.load_config(config_file)
        self.hostname = socket.gethostname()
        
    def setup_logging(self):
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('agent.log'),
                logging.StreamHandler(sys.stdout)
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def load_config(self, config_file):
        config = configparser.ConfigParser()
        
        # Default configuration for Mac
        default_config = {
            'API': {
                'base_url': 'http://localhost:8000',
                'api_key': 'mac-agent-key-2025',
                'endpoint': '/api/processes/',
                'timeout': '30'
            },
            'AGENT': {
                'interval': '60',
                'max_retries': '3'
            }
        }
        
        if not os.path.exists(config_file):
            config.read_dict(default_config)
            with open(config_file, 'w') as f:
                config.write(f)
            self.logger.info(f"Created default config file: {config_file}")
        else:
            config.read(config_file)
            
        return config
    
    def get_process_info(self):
        """Collect information about all running processes on Mac"""
        processes = []
        
        try:
            # Get all processes with CPU percentage (requires time interval)
            for proc in psutil.process_iter(['pid', 'ppid', 'name', 'memory_info', 'status', 'create_time']):
                try:
                    pinfo = proc.info
                    
                    # Get CPU percentage (this call may take a moment)
                    try:
                        cpu_percent = proc.cpu_percent(interval=0.1)
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        cpu_percent = 0.0
                    
                    # Calculate memory percentage
                    memory_percent = 0
                    if pinfo['memory_info']:
                        total_memory = psutil.virtual_memory().total
                        memory_percent = (pinfo['memory_info'].rss / total_memory) * 100
                    
                    process_data = {
                        'pid': pinfo['pid'],
                        'ppid': pinfo['ppid'],
                        'name': pinfo['name'] or 'Unknown',
                        'cpu_percent': float(cpu_percent),
                        'memory_percent': round(memory_percent, 2),
                        'memory_info': int(pinfo['memory_info'].rss if pinfo['memory_info'] else 0),
                        'status': pinfo['status'] or 'unknown',
                        'create_time': float(pinfo['create_time'] or 0)
                    }
                    
                    processes.append(process_data)
                    
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    continue
                except Exception as e:
                    self.logger.warning(f"Error processing PID {proc.pid}: {e}")
                    continue
                    
        except Exception as e:
            self.logger.error(f"Error collecting process information: {e}")
            return []
            
        self.logger.info(f"Collected information for {len(processes)} processes")
        return processes
    
    def send_data(self, data):
        """Send process data to the Django backend"""
        url = self.config['API']['base_url'] + self.config['API']['endpoint']
        headers = {
            'Content-Type': 'application/json',
            'X-API-Key': self.config['API']['api_key']
        }
        
        payload = {
            'hostname': self.hostname,
            'processes': data
        }
        
        max_retries = int(self.config['AGENT']['max_retries'])
        timeout = int(self.config['API']['timeout'])
        
        for attempt in range(max_retries):
            try:
                response = requests.post(
                    url, 
                    data=json.dumps(payload), 
                    headers=headers, 
                    timeout=timeout
                )
                
                if response.status_code == 201:
                    self.logger.info(f"Successfully sent data to backend (attempt {attempt + 1})")
                    return True
                else:
                    self.logger.error(f"Backend returned status {response.status_code}: {response.text}")
                    
            except requests.exceptions.ConnectionError:
                self.logger.error(f"Connection error (attempt {attempt + 1}/{max_retries})")
            except requests.exceptions.Timeout:
                self.logger.error(f"Request timeout (attempt {attempt + 1}/{max_retries})")
            except Exception as e:
                self.logger.error(f"Unexpected error (attempt {attempt + 1}/{max_retries}): {e}")
            
            if attempt < max_retries - 1:
                time.sleep(5)  # Wait before retry
        
        self.logger.error("Failed to send data after all retry attempts")
        return False
    
    def run_once(self):
        """Run the monitoring cycle once"""
        self.logger.info("Starting process monitoring cycle")
        
        # Collect process data
        processes = self.get_process_info()
        
        if not processes:
            self.logger.warning("No process data collected")
            return False
        
        # Send data to backend
        success = self.send_data(processes)
        
        if success:
            self.logger.info("Monitoring cycle completed successfully")
        else:
            self.logger.error("Monitoring cycle failed")
            
        return success
    
    def run_continuous(self):
        """Run the agent continuously"""
        interval = int(self.config['AGENT']['interval'])
        self.logger.info(f"Starting continuous monitoring (interval: {interval}s)")
        
        try:
            while True:
                try:
                    start_time = time.time()
                    self.run_once()
                    
                    # Calculate sleep time to maintain interval
                    elapsed = time.time() - start_time
                    sleep_time = max(0, interval - elapsed)
                    
                    if sleep_time > 0:
                        time.sleep(sleep_time)
                        
                except KeyboardInterrupt:
                    self.logger.info("Monitoring stopped by user")
                    break
                except Exception as e:
                    self.logger.error(f"Unexpected error in main loop: {e}")
                    time.sleep(10)  # Wait before continuing
        except KeyboardInterrupt:
            self.logger.info("Agent stopped by user")

def main():
    """Main entry point"""
    print("🖥️  Process Monitor Agent for Mac M2")
    print("===================================")
    
    agent = ProcessMonitorAgent()
    
    if len(sys.argv) > 1 and sys.argv[1] == '--once':
        # Run once and exit
        print("Running single monitoring cycle...")
        success = agent.run_once()
        print("✅ Success!" if success else "❌ Failed!")
        sys.exit(0 if success else 1)
    else:
        # Run continuously
        print("Starting continuous monitoring...")
        print("Press Ctrl+C to stop")
        try:
            agent.run_continuous()
        except Exception as e:
            agent.logger.error(f"Fatal error: {e}")
            sys.exit(1)

if __name__ == "__main__":
    main()
