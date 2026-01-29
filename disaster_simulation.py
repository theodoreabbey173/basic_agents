"""
LAB 2: PERCEPTION AND ENVIRONMENT MODELING
Simple Disaster Environment Simulation with SensorAgent
"""

import random
import time
from datetime import datetime
from enum import Enum


class DisasterType(Enum):
    """Types of disasters that can occur"""
    EARTHQUAKE = "Earthquake"
    FLOOD = "Flood"
    FIRE = "Fire"
    STORM = "Storm"


class SeverityLevel(Enum):
    """Severity levels for disasters"""
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4


class DisasterEnvironment:
    """Simulated environment that generates disaster events"""
    
    def __init__(self):
        self.current_conditions = {
            'temperature': 25,
            'humidity': 50,
            'wind_speed': 10,
            'active_disasters': []
        }
    
    def generate_disaster_event(self):
        """Randomly generate a disaster event"""
        if random.random() < 0.3:  # 30% chance of disaster
            disaster_type = random.choice(list(DisasterType))
            severity = random.choice(list(SeverityLevel))
            location = f"Zone-{random.randint(1, 5)}"
            
            event = {
                'type': disaster_type.value,
                'severity': severity.name,
                'severity_level': severity.value,
                'location': location,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            self.current_conditions['active_disasters'].append(event)
            return event
        return None
    
    def get_conditions(self):
        """Return current environmental conditions"""
        # Simulate changing conditions
        self.current_conditions['temperature'] += random.uniform(-2, 2)
        self.current_conditions['humidity'] += random.uniform(-5, 5)
        self.current_conditions['wind_speed'] += random.uniform(-3, 3)
        
        return self.current_conditions.copy()


class SensorAgent:
    """Agent that monitors the environment and detects disasters"""
    
    def __init__(self, agent_id, environment):
        self.agent_id = agent_id
        self.environment = environment
        self.event_log = []
    
    def perceive(self):
        """Sense the current environment conditions"""
        conditions = self.environment.get_conditions()
        disaster = self.environment.generate_disaster_event()
        
        percept = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'conditions': conditions,
            'new_disaster': disaster
        }
        
        return percept
    
    def monitor(self):
        """Monitor the environment and log events"""
        percept = self.perceive()
        
        # Log the perception
        log_entry = {
            'agent_id': self.agent_id,
            'timestamp': percept['timestamp'],
            'temperature': round(percept['conditions']['temperature'], 1),
            'humidity': round(percept['conditions']['humidity'], 1),
            'wind_speed': round(percept['conditions']['wind_speed'], 1),
            'active_disasters': len(percept['conditions']['active_disasters'])
        }
        
        # If new disaster detected, add to log
        if percept['new_disaster']:
            log_entry['new_disaster'] = percept['new_disaster']
            print(f"\n⚠️  ALERT - {self.agent_id} detected new disaster!")
            print(f"   Type: {percept['new_disaster']['type']}")
            print(f"   Severity: {percept['new_disaster']['severity']}")
            print(f"   Location: {percept['new_disaster']['location']}")
        
        self.event_log.append(log_entry)
        
        print(f"\n[{percept['timestamp']}] {self.agent_id} Monitoring:")
        print(f"  Temperature: {log_entry['temperature']}°C")
        print(f"  Humidity: {log_entry['humidity']}%")
        print(f"  Wind Speed: {log_entry['wind_speed']} km/h")
        print(f"  Active Disasters: {log_entry['active_disasters']}")
        
        return percept
    
    def save_log(self, filename="event_log.txt"):
        """Save event log to file"""
        with open(filename, 'w') as f:
            f.write("=" * 60 + "\n")
            f.write("SENSOR AGENT EVENT LOG\n")
            f.write("=" * 60 + "\n\n")
            
            for entry in self.event_log:
                f.write(f"Timestamp: {entry['timestamp']}\n")
                f.write(f"Agent: {entry['agent_id']}\n")
                f.write(f"Temperature: {entry['temperature']}°C\n")
                f.write(f"Humidity: {entry['humidity']}%\n")
                f.write(f"Wind Speed: {entry['wind_speed']} km/h\n")
                f.write(f"Active Disasters: {entry['active_disasters']}\n")
                
                if 'new_disaster' in entry:
                    f.write(f"\n⚠️  NEW DISASTER DETECTED:\n")
                    f.write(f"  Type: {entry['new_disaster']['type']}\n")
                    f.write(f"  Severity: {entry['new_disaster']['severity']} (Level {entry['new_disaster']['severity_level']})\n")
                    f.write(f"  Location: {entry['new_disaster']['location']}\n")
                
                f.write("\n" + "-" * 60 + "\n\n")
        
        print(f"\n✅ Event log saved to {filename}")


def main():
    """Run the disaster monitoring simulation"""
    print("=" * 60)
    print("DISASTER ENVIRONMENT MONITORING SIMULATION")
    print("=" * 60)
    
    # Create environment and sensor agent
    environment = DisasterEnvironment()
    sensor_agent = SensorAgent("SensorAgent-001", environment)
    
    # Monitor for 10 cycles
    monitoring_cycles = 10
    
    print(f"\nStarting monitoring for {monitoring_cycles} cycles...")
    print("(Press Ctrl+C to stop early)\n")
    
    try:
        for cycle in range(monitoring_cycles):
            print(f"\n{'=' * 60}")
            print(f"CYCLE {cycle + 1}/{monitoring_cycles}")
            print('=' * 60)
            
            sensor_agent.monitor()
            time.sleep(2)  # Wait 2 seconds between cycles
            
    except KeyboardInterrupt:
        print("\n\n⚠️  Monitoring stopped by user")
    
    # Save log to file
    sensor_agent.save_log("/home/claude/event_log.txt")
    
    print("\n" + "=" * 60)
    print("SIMULATION COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()