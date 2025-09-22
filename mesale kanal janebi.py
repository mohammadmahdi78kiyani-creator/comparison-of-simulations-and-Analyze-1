
import time
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
def sensitive_crypto_op(data_size, secret_bit):
	"""
Simulates a cryptographic operation whose execution time depends on 'secret_bit'.
If secret_bit == 1, performs additional time-consuming operations.
"""
	base_time = 0.0001
	_ = [0] * data_size
	if secret_bit == 1:
		time.sleep(np.random.uniform(0.00005, 0.00015))
		return base_time + np.random.uniform(0.0001, 0.0002)
	else:
		time.sleep(np.random.uniform(0.00001, 0.00005))
		return base_time + np.random.uniform(0.00001, 0.00005)

	
def constant_time_crypto_op(data_size, secret_bit):
	"""
Simulates a constant-time cryptographic operation.
Execution time is independent of 'secret_bit'.
"""
	base_time = 0.0001
	_ = [0] * data_size
	time.sleep(np.random.uniform(0.00003, 0.00007))
	return base_time + np.random.uniform(0.00003, 0.00007)

num_measurements = 1000
data_size_param = 1000
secret_bits = np.array([0] * (num_measurements // 2) + [1] * (num_measurements // 2))
np.random.shuffle(secret_bits)
print("Simulating timing leak for vulnerable operation...")
vulnerable_times = [sensitive_crypto_op(data_size_param, b) for b in secret_bits]
print("Simulating constant-time operation...")
constant_times = [constant_time_crypto_op(data_size_param, b) for b in secret_bits]
vulnerable_times_us = np.array(vulnerable_times) * 1_000_000
constant_times_us = np.array(constant_times) * 1_000_000
plt.figure(figsize=(14, 6))
sns.scatterplot(x=secret_bits, y=vulnerable_times_us, alpha=0.5, hue=secret_bits, palette={0: 'blue', 1: 'red'})
plt.title('Simulated Timing Leakage — Vulnerable Operation', fontsize=16)
plt.xlabel('Secret Bit Value', fontsize=14)
plt.ylabel('Execution Time (µs)', fontsize=14)
plt.xticks([0, 1], ['Secret Bit = 0', 'Secret Bit = 1'], fontsize=12)
plt.yticks(fontsize=12)

plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(title='Secret Bit', loc='upper left', fontsize=10)
plt.tight_layout()
plt.show()
plt.figure(figsize=(14, 6))
sns.scatterplot(x=secret_bits, y=constant_times_us, alpha=0.5, hue=secret_bits, palette={0: 'green', 1: 'purple'})
plt.title('Simulated Constant-Time Operation (Proposed Algorithm)', fontsize=16)
plt.xlabel('Secret Bit Value', fontsize=14)
plt.ylabel('Execution Time (µs)', fontsize=14)
plt.xticks([0, 1], ['Secret Bit = 0', 'Secret Bit = 1'], fontsize=12)
plt.yticks(fontsize=12)

plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(title='Secret Bit', loc='upper left', fontsize=10)

plt.tight_layout()
plt.show()
times_vulnerable_0 = vulnerable_times_us[secret_bits == 0]
times_vulnerable_1 = vulnerable_times_us[secret_bits == 1]
t_stat_vuln, p_val_vuln = stats.ttest_ind(times_vulnerable_0, times_vulnerable_1, equal_var=False)
print("\n--- Statistical Analysis: Vulnerable Operation ---")

print(f"  Avg time (bit=0): {np.mean(times_vulnerable_0):.2f} µs")

print(f"  Avg time (bit=1): {np.mean(times_vulnerable_1):.2f} µs")

print(f"  T-statistic: {t_stat_vuln:.2f}")

print(f"  p-value: {p_val_vuln:.4f}")

if p_val_vuln < 0.05:
	print("  Conclusion: Statistically significant timing leak detected (p < 0.05).")
else:
	print("  Conclusion: No statistically significant difference detected (p >= 0.05).")


times_constant_0 = constant_times_us[secret_bits == 0]
times_constant_1 = constant_times_us[secret_bits == 1]
t_stat_const, p_val_const = stats.ttest_ind(times_constant_0, times_constant_1, equal_var=False)
print("\n--- Statistical Analysis: Constant-Time Operation ---")


print(f"  Avg time (bit=0): {np.mean(times_constant_0):.2f} µs")
 
print(f"  Avg time (bit=1): {np.mean(times_constant_1):.2f} µs")
  
print(f"  T-statistic: {t_stat_const:.2f}")
 
print(f"  p-value: {p_val_const:.4f}")
  
if p_val_const < 0.05:
	print("  Conclusion: Statistically significant difference detected (p < 0.05). Potential leak.")

	
