# Problem 1: Multiples of 3 or 5
import time

start = time.time()
multiples = []
for num in range(1,1000):
    if num % 3 == 0 or num % 5 == 0:
        multiples.append(num)
end = time.time()
loop_time = end - start

start = time.time() 
multiples_comp = []       
multiples_comp = [num for num in range(1000) if num % 3 == 0 or num % 5 == 0]
end = time.time()
comp_time = end - start

print(f"Loop: {loop_time} seconds")
print(f"Comprehension: {comp_time} seconds")
print(f"Comprehension is {loop_time/comp_time:.2f}x faster")
