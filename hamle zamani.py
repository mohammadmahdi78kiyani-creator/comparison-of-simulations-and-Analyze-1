
import time
import random
import seaborn as sns
import matplotlib.pyplot as plt
def sensitive_crypto_op(secret_bit):
	start = time.perf_counter()
	if secret_bit == 1:
		time.sleep(0.0002)
	else:
		time.sleep(0.0001)
	end = time.perf_counter()
	return end - start

def simulate_timing_attack(num_samples=100):
	measurements = []
	secret_bits = [random.randint(0, 1) for _ in range(num_samples)]
	for bit in secret_bits:
		duration = sensitive_crypto_op(bit)
		measurements.append((bit, duration))
	return measurements

def analyze_results(data):
	bits = [item[0] for item in data]
	times = [item[1] for item in data]
	sns.boxplot(x=bits, y=times)
	plt.xlabel("Secret Bit")
	plt.ylabel("Execution Time (seconds)")
	plt.title("Timing Difference Based on Secret Bit")
	plt.grid(True)
	plt.show()

	
data = simulate_timing_attack()
analyze_results(data)

