import time

def execution_time_logger(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()          # Start timer
        result = func(*args, **kwargs)    # Call the original function
        end_time = time.time()            # End timer
        
        print(f"Function '{func.__name__}' executed in {end_time - start_time:.4f} seconds")
        return result
    
    return wrapper

@execution_time_logger
def calculate_sum(n):
    total = 0
    for i in range(n):
        total += i
    return total

result = calculate_sum(10)
print(f"Sum: {result}")

