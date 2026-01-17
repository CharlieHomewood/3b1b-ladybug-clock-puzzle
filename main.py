import random
from tqdm import tqdm
import matplotlib.pyplot as plt
import seaborn as sns

random.seed(123)

start_position = 12
clock_numbers = [i for i in range(1,13)]

n_simulations = 500_000

def simulate_ladybug_walk(start_position: int, n_simulations: int) -> list:

    results = []

    for i in tqdm(range(n_simulations)):

        current_position = start_position
        clock_numbers = list(range(1,13))
        path = []

        while clock_numbers:
            path.append(current_position)

            if current_position in clock_numbers:
                visited = current_position
            
            left_neighbour  = (current_position - 2) % 12 + 1
            right_neighbour = current_position % 12 + 1
            current_position = random.choice([left_neighbour, right_neighbour])

            if visited in clock_numbers:
                clock_numbers.remove(visited)
        
        results_dict = {
            "last_visited": path[-1],
            "path": path
        }

        results.append(results_dict)
    
    return results

results = simulate_ladybug_walk(start_position=start_position, n_simulations=n_simulations)
last_visited = [result["last_visited"] for result in results]

sns.countplot(
    x=last_visited,
    color="green"
)

plt.title(f"Distribution of Last Visited Clock Numbers\n by the Ladybug ({n_simulations:,} simulations)", weight="bold")
plt.xlabel("Clock Numbers", weight="bold")
plt.ylabel("Count", weight="bold")
plt.savefig("simulation_results.png")