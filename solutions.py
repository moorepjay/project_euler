# Problem 2: Even FIbonacci Numbers
seq = [1,2]

while seq[-1] < 4000000:
    fib = seq[-2] + seq[-1]
    if seq[-1] > 4000000:
        break
    seq.append(fib)

final_fibs = [num for num in seq if num % 2 == 0]
print(sum(final_fibs))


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
