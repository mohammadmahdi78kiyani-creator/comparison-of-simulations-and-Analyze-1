import matplotlib.pyplot as plt
import numpy as np
import pandas as pd



# Example code for generating memory usage plot (synthetic data)
# Let's assume these are memory usage results (in kilobytes)
classic_memory_ubuntu = [0.1, 0.2, 0.5, 1.2, 2.5]
optimized_memory_ubuntu = [0.08, 0.15, 0.4, 1.0, 2.0]
module_sizes = [128, 256, 512, 1024, 2048]

plt.figure(figsize=(12, 7))
plt.plot(module_sizes, [m * 1024 for m in classic_memory_ubuntu], marker='o', linestyle='-', label='Classic Multiplication (Memory Usage)')
plt.plot(module_sizes, [m * 1024 for m in optimized_memory_ubuntu], marker='x', linestyle='--', label='Proposed Optimized Algorithm (Memory Usage)')

plt.title('Memory Usage Comparison of Algorithms (Ubuntu)')
plt.xlabel('Module Size (bits)')
plt.ylabel('Memory Usage (Bytes)')
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.xscale('log', base=2)
plt.xticks(module_sizes, [str(s) for s in module_sizes])
plt.tight_layout()

classic_memory_ubuntu = [0.1, 0.2, 0.5, 1.2, 2.5]
optimized_memory_ubuntu = [0.08, 0.15, 0.4, 1.0, 2.0]
module_sizes = [128, 256, 512, 1024, 2048]
plt.figure(figsize=(12, 7))

plt.plot(module_sizes, [m * 1024 for m in classic_memory_ubuntu], marker='o', linestyle='-', label='Classic Multiplication (Memory Usage)')

plt.plot(module_sizes, [m * 1024 for m in optimized_memory_ubuntu], marker='x', linestyle='--', label='Proposed Optimized Algorithm (Memory Usage)')

plt.title('Memory Usage Comparison of Algorithms (Ubuntu)')

plt.xlabel('Module Size (bits)')

plt.ylabel('Memory Usage (Bytes)')

plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.xscale('log', base=2)
plt.xticks(module_sizes, [str(s) for s in module_sizes])
plt.tight_layout()
plt.show()
plt.show()
 
data_sizes = [100, 200, 500, 1000]
classic_throughput = [500, 300, 150, 80]
optimized_throughput = [800, 600, 350, 200]
plt.figure(figsize=(12, 7))

plt.plot(data_sizes, classic_throughput, marker='o', linestyle='-', label='Classic Throughput')

plt.plot(data_sizes, optimized_throughput, marker='x', linestyle='--', label='Proposed Optimized Throughput')

plt.title('Cryptographic Protocol Throughput Comparison', fontsize=16)

plt.xlabel('Data Size / Operation Complexity', fontsize=14)

plt.ylabel('Throughput (operations per second)', fontsize=14)

plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(fontsize=12)
plt.tight_layout()
plt.show()

module_sizes = [128, 256, 512, 1024, 2048]
classic_times_ubuntu = [10, 50, 200, 800, 3000]
montgomery_times_ubuntu = [8, 30, 100, 350, 1200]
optimized_times_ubuntu = [5, 15, 50, 150, 450]
classic_times_pi = [20, 100, 400, 1600, 6000]
optimized_times_pi = [10, 40, 130, 400, 1500]
df_ubuntu = pd.DataFrame({
	'Module_Size': module_sizes,
	 'Classic': classic_times_ubuntu,
	'Montgomery': montgomery_times_ubuntu,
	'Optimized': optimized_times_ubuntu
	})
df_pi = pd.DataFrame({
	'Module_Size': module_sizes,
	'Classic': classic_times_pi,
	'Optimized': optimized_times_pi
	})
plt.figure(figsize=(12, 7))

plt.plot(module_sizes, classic_times_ubuntu, marker='o', linestyle='-', label='Classic Multiplication (Ubuntu)')

plt.plot(module_sizes, montgomery_times_ubuntu, marker='s', linestyle='--', label='Montgomery Multiplication (Ubuntu)')

plt.plot(module_sizes, optimized_times_ubuntu, marker='^', linestyle='-', label='Proposed Optimized Algorithm (Ubuntu)', linewidth=2)

plt.title('Average Execution Time Comparison of Modular Multiplication Algorithms (Ubuntu)', fontsize=16)

plt.xlabel('Module Size (bits)', fontsize=14)

plt.ylabel('Average Execution Time (µs)', fontsize=14)

plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.xscale('log', base=2)
plt.xticks(module_sizes, [str(s) for s in module_sizes])
plt.tight_layout()
plt.show()
plt.figure(figsize=(12, 7))

plt.plot(module_sizes, classic_times_pi, marker='o', linestyle='-', label='Classic Multiplication (Raspberry Pi 5)')
plt.plot(module_sizes, optimized_times_pi, marker='^', linestyle='-', label='Proposed Optimized Algorithm (Raspberry Pi 5)', linewidth=2)
plt.title('Average Execution Time Comparison of Algorithms (Raspberry Pi 5)', fontsize=16)

plt.xlabel('Module Size (bits)', fontsize=14)

plt.ylabel('Average Execution Time (µs)', fontsize=14)

plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.xscale('log', base=2)
plt.xticks(module_sizes, [str(s) for s in module_sizes])
plt.tight_layout()
plt.show()
