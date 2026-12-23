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
def count_running(instances):
    return "Running instances: {}".format(sum (1 for instance in instances if instance["status"]=="running"))
    

def count_stopped(instances):
	return "Stopped instances: {}".format(sum(1 for instance in instances if instance["status"]=="stopped"))
    

def find_high_cpu(instances, threshold):
	return "High CPU instances: {}".format(", ".join(instance["name"] for instance in instances if instance["cpu"] > threshold))
	


def average_cpu(instances):
	x=[instance["cpu"] for instance in instances if instance["status"]=="running"]
	return "Average running CPU:{}%".format(sum(x)/len(x) if x else 0)
    

def test_ans():
    assert count_running(instances) == "Running instances: 3"
    assert count_stopped(instances) == "Stopped instances: 2"
    assert find_high_cpu(instances, 80) == "High CPU instances: vm01, vm03"
    assert average_cpu(instances) == "Average running CPU:74.0%"