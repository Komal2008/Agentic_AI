# Vacuum Cleaner Reflex Agent
# Simple AI Agent using IF-ELSE rules

# Environment with two rooms
environment = {
    'A': 'Dirty',
    'B': 'Dirty'
}

# Initial location of vacuum cleaner
vacuum_location = 'A'

# Reflex agent function
def reflex_agent(location, status):
    if status == 'Dirty':
        return 'Suck'
    elif location == 'A':
        return 'Right'
    elif location == 'B':
        return 'Left'

print("Initial Environment:", environment)
print("Initial Vacuum Location:", vacuum_location)
print()

# Agent execution for fixed number of steps
for step in range(4):
    print(f"Step {step + 1}:")

    # Decide action based on current percept
    action = reflex_agent(vacuum_location, environment[vacuum_location])
    print("Action:", action)

    # Perform action
    if action == 'Suck':
        environment[vacuum_location] = 'Clean'
    elif action == 'Right':
        vacuum_location = 'B'
    elif action == 'Left':
        vacuum_location = 'A'

    print("Environment:", environment)
    print("Vacuum Location:", vacuum_location)
    print("-" * 40)