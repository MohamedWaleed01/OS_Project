import matplotlib.pyplot as plt


def calculate_seek_distance(order, start):
    total_distance = 0
    current = start

    for request in order:
        total_distance += abs(request - current)
        current = request

    return total_distance


def make_result(order, movement_path, start):
    return {
        "Order: ": order,
        "Movement Path: ": movement_path,
        "Total Distance: ": calculate_seek_distance(movement_path, start)
    }


def FirstComeFirstServe(request_queue, start):
    order = request_queue.copy()
    return make_result(order, order, start)


def ShortestSeekTimeFirst(request_queue, start):
    requests = request_queue.copy()
    current = start
    order = []

    while requests:
        closest_request = min(requests, key=lambda x: abs(x - current))
        order.append(closest_request)
        requests.remove(closest_request)
        current = closest_request

    return make_result(order, order, start)


def SCAN(request_queue, start, direction, total_cylinders):
    requests = request_queue.copy()
    order = []
    movement_path = []
    left = []
    right = []

    for request in requests:
        if request < start:
            left.append(request)
        else:
            right.append(request)

    left.sort()
    right.sort()

    if direction == "right":
        order.extend(right)
        movement_path.extend(right)

        if left or right:
            movement_path.append(total_cylinders - 1)

        left.reverse()
        order.extend(left)
        movement_path.extend(left)
    else:
        left.reverse()
        order.extend(left)
        movement_path.extend(left)

        if left or right:
            movement_path.append(0)

        order.extend(right)
        movement_path.extend(right)

    return make_result(order, movement_path, start)


def C_SCAN(request_queue, start, direction, total_cylinders):
    requests = request_queue.copy()
    order = []
    movement_path = []
    left = []
    right = []

    for request in requests:
        if request < start:
            left.append(request)
        else:
            right.append(request)

    left.sort()
    right.sort()

    if direction == "right":
        order.extend(right)
        movement_path.extend(right)

        if left or right:
            movement_path.append(total_cylinders - 1)
            movement_path.append(0)

        order.extend(left)
        movement_path.extend(left)
    else:
        left.reverse()
        order.extend(left)
        movement_path.extend(left)

        if left or right:
            movement_path.append(0)
            movement_path.append(total_cylinders - 1)

        right.reverse()
        order.extend(right)
        movement_path.extend(right)

    return make_result(order, movement_path, start)


def LOOK(request_queue, start, direction):
    requests = request_queue.copy()
    order = []
    left = []
    right = []

    for request in requests:
        if request < start:
            left.append(request)
        else:
            right.append(request)

    left.sort()
    right.sort()

    if direction == "right":
        order.extend(right)
        left.reverse()
        order.extend(left)
    else:
        left.reverse()
        order.extend(left)
        order.extend(right)

    return make_result(order, order, start)


def C_LOOK(request_queue, start, direction):
    requests = request_queue.copy()
    order = []
    left = []
    right = []

    for request in requests:
        if request < start:
            left.append(request)
        else:
            right.append(request)

    left.sort()
    right.sort()

    if direction == "right":
        order.extend(right)
        order.extend(left)
    else:
        left.reverse()
        order.extend(left)
        right.reverse()
        order.extend(right)

    return make_result(order, order, start)


def LIFO(request_queue, start):
    order = request_queue[::-1]
    return make_result(order, order, start)


def validate_inputs(request_queue, start, direction, total_cylinders):
    if total_cylinders <= 0:
        raise ValueError("Total cylinders must be greater than 0.")

    if direction != "right" and direction != "left":
        raise ValueError("Direction must be either 'right' or 'left'.")

    if start < 0 or start >= total_cylinders:
        raise ValueError("Initial head position is outside the valid cylinder range.")

    for request in request_queue:
        if request < 0 or request >= total_cylinders:
            raise ValueError("A request is outside the valid cylinder range.")


def print_results(results):
    print("Disk Scheduling Results")
    print("-" * 60)

    for algorithm_name, result in results.items():
        print(algorithm_name)
        print("Order:", result["Order: "])

        if result["Movement Path: "] != result["Order: "]:
            print("Movement Path:", result["Movement Path: "])

        print("Total Distance:", result["Total Distance: "])
        print()


def plot_movement(order, start, algorithm_name):
    positions = [start] + order
    steps = list(range(len(positions)))

    plt.figure(figsize=(10, 5))
    plt.plot(steps, positions, marker='o')

    for i, position in enumerate(positions):
        plt.annotate(
            str(position),
            (steps[i], position),
            textcoords="offset points",
            xytext=(0, 10),
            ha='center'
        )

    plt.title(f"{algorithm_name} Disk Scheduling")
    plt.xlabel("Step")
    plt.ylabel("Cylinder Position")
    plt.grid(True)
    plt.tight_layout()


def compare_algorithms(results):
    names = []
    distances = []

    for algo, result in results.items():
        names.append(algo)
        distances.append(result["Total Distance: "])

    plt.figure(figsize=(10, 5))
    plt.bar(names, distances)

    plt.title("Disk Scheduling Comparison")
    plt.xlabel("Algorithms")
    plt.ylabel("Total Seek Distance")
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()


def main():
    queue = [98, 183, 37, 122, 14, 124, 65, 67]
    start = 53
    direction = "right"
    total_cylinders = 200

    validate_inputs(queue, start, direction, total_cylinders)

    results = {
        "FCFS": FirstComeFirstServe(queue, start),
        "SSTF": ShortestSeekTimeFirst(queue, start),
        "SCAN": SCAN(queue, start, direction, total_cylinders),
        "C-SCAN": C_SCAN(queue, start, direction, total_cylinders),
        "LOOK": LOOK(queue, start, direction),
        "C-LOOK": C_LOOK(queue, start, direction),
        "LIFO": LIFO(queue, start)  # BONUS ALGORITHM
    }

    print_results(results)

    for algorithm_name, result in results.items():
        plot_movement(result["Movement Path: "], start, algorithm_name)

    compare_algorithms(results)
    plt.show()


if __name__ == "__main__":
    main()
