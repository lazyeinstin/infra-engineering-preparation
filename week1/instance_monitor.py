instances = [
    {"name": "vm01", "status": "running", "cpu": 85},
    {"name": "vm02", "status": "stopped", "cpu": 0},
    {"name": "vm03", "status": "running", "cpu": 92},
    {"name": "vm04", "status": "running", "cpu": 45},
    {"name": "vm05", "status": "stopped", "cpu": 0}
]

#Implement reusable functions with the following names:

"""
Total instances: 5
Running instances: 3
Stopped instances: 2
High CPU instances: vm01, vm03
Average running CPU: 74.0%"""
def count_running(instances)->int:
    return sum (1 for instance in instances if instance["status"]=="running")
    

def count_stopped(instances)->int:
	return sum(1 for instance in instances if instance["status"]=="stopped")
    

def find_high_cpu(instances, threshold)->list:
	return [instance["name"] for instance in instances if instance["cpu"] > threshold]
	


def average_cpu(instances)->float:
	x=[instance["cpu"] for instance in instances if instance["status"]=="running"]
	return (sum(x)/len(x) if x else 0)
    

def test_ans():
    assert count_running(instances) == 3
    assert count_stopped(instances) == 2
    assert find_high_cpu(instances, 80) == ["vm01", "vm03"]
    assert average_cpu(instances) == 74.0

    assert count_running(instances)

print("Total instances:", len(instances))
print("Running instances:", count_running(instances))
print("Stopped instances:", count_stopped(instances))
print("High CPU instances:", find_high_cpu(instances, 80))
print("Average running CPU:", average_cpu(instances))



