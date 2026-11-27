queue = []

# Insert elements (Enqueue)
queue.append(10)
queue.append(20)
queue.append(30)

print("Queue:", queue)

# Delete element (Dequeue)
x = queue.pop(0)
print("Deleted element:", x)

# Front element
print("Front element:", queue[0])

# Display Queue
print("Updated Queue:", queue)