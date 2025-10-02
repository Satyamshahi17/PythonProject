# 0-1 Knapsack Problem using Genetic Algorithm

This project solves the **0-1 Knapsack Problem** using a **Genetic Algorithm (GA)** approach in Python.

The **Knapsack Problem** is a classic optimization problem:  
> Given a set of items, each with a **value** and a **weight**, select items such that the **total value** is maximized without exceeding the **weight limit**.

---

## Features
- Implements a **Genetic Algorithm** with:
  - Genome representation (`0` or `1` for each item)
  - Fitness function (maximizes value under weight limit)
  - Selection (weighted random sampling)
  - Crossover (single-point crossover)
  - Mutation (random bit flips)
- Tracks:
  - **Number of generations** until convergence
  - **Best solution (set of items)**
  - **Best fitness (total value)**

---

## How it works
Genome Representation:
Each candidate solution is a binary list (e.g. [1,0,1,0,1]), where 1 means the item is included, 0 means excluded.

Population Generation:
Randomly generates an initial population of genomes.

Fitness Function:
Calculates the total value of selected items.
If the total weight exceeds the limit → fitness = 0.

Selection:
Chooses parents based on fitness-proportional probability.

Crossover:
Performs single-point crossover between parents.

Mutation:
Randomly flips some genes (0 ↔ 1) with a given probability.

Evolution:
Runs for a maximum number of generations or until fitness limit is reached.

## Items Used
The items are represented using a `namedtuple`:

```python
Thing = namedtuple("Thing", ["name", "value", "weight"])

things = [
    Thing("Laptop", 500, 2200),
    Thing("Headphones", 150, 160),
    Thing("Coffee Mug", 60, 350),
    Thing("Notepad", 40, 333),
    Thing("Water Bottle", 30, 192)
]


