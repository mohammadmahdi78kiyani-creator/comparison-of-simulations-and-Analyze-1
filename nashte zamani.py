import time
import random
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
def sensitive_crypto_op(secret_bit):
	start = time.perf_counter()
	if secret_bit == 1:
		time.sleep(0.0002)
	else:
		time.sleep(0.0001)
	end = time.perf_counter()
	return end - start

def generate_timing_data(num_samples=200):
	data = []
	for _ in range(num_samples):
		bit = random.randint(0, 1)
		duration = sensitive_crypto_op(bit)
		data.append((bit, duration))
	return data

def analyze_timing_leakage(data):
	bits = np.array([item[0] for item in data])
	times = np.array([item[1] for item in data])
	group0 = times[bits == 0]
	group1 = times[bits == 1]
	t_stat, p_value = stats.ttest_ind(group0, group1)
	sns.boxplot(x=bits, y=times)
	plt.xlabel("Secret Bit Value")
	plt.ylabel("Execution Time (seconds)")
	plt.title("Statistical Analysis of Timing Leak Based on Secret Bit")
	plt.grid(True)
	plt.show()
	print(f"Average time for bit 0: {group0.mean():.6f} seconds")
	print(f"Average time for bit 1: {group1.mean():.6f} seconds")
	print(f"T-test result: t = {t_stat:.4f}, p-value = {p_value:.6f}")
	if p_value < 0.05:
		print("Conclusion: Statistically significant timing difference detected.")
	else:
		print("Conclusion: No statistically significant timing difference detected.")

		
data = generate_timing_data()
analyze_timing_leakage(data)





