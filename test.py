from memory import store_interaction

memory = []

# Performance test
for i in range(1000):
    store_interaction(memory, f"Q{i}", f"A{i}", i % 10)

print("Final memory size (should be 100):", len(memory))
