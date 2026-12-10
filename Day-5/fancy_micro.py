from collections import deque

operations = ["7", "*5", "1->9", "/3", "oct", "0->5", "9", "*9", "bksp"]


def operate (value, operation):
    if operation.isdigit():
        return str(int(value + operation))
    
    elif operation.startswith("*"):
        return str(int(value) * int(operation[1:]))
    
    elif operation.startswith("/"):
        return str(int(value) // int(operation[1:]))

    elif "->" in operation:
        a, b = operation.split("->")
        return value.replace(a, b)
    
    elif operation == "oct":
        return format(int(value), "o")
    
    elif operation == "bksp":
        return value[:-1] or "0"
    
    
    
def solve(operations):
    results = {"0"}
    queue = deque(["0"])

    while queue:
        value = queue.popleft()

        for operation in operations:
            new_value = operate(value, operation)

            if len(new_value) < 5 and new_value not in results:
                results.add(new_value)
                queue.append(new_value)
        
    return sum(int(value) for value in results)



print(f"Solution: {solve(operations)}")
