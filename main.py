#0-1 Napsack problem solution optimization using Genetic Algorithm
from collections import namedtuple
import time
from random import choices, randint, randrange, random
#genetic representation of a solution
from typing import List, Callable

Genome = List[int]
Population = List[Genome]
FitnessFunc = Callable[[Genome], int]
PopulateFunc = Callable[[int, int], Population]
SelectionFunc = Callable[[Population, FitnessFunc], tuple[Genome, Genome]]
CrossoverFunc = Callable[[Genome, Genome], tuple[Genome, Genome]]
MutationFunc = Callable[[Genome], Genome]
Thing = namedtuple('Thing', ['name', 'value', 'weight'])

things = [
    Thing('Laptop', 500, 2200),
    Thing('Headphones', 150, 160),
    Thing('Coffee Mug', 60, 350),
    Thing('Notepad', 40, 333),
    Thing('Water Bottle', 30, 192)
]

def generate_genome(length: int) -> Genome:
    return choices([0,1], k = length)
#function to generate new functions

def generate_population(size: int, genome_length: int) -> Population:
    return [generate_genome(genome_length) for _ in range(size)]

#fitness function

def fitness(genome: Genome, things: list[Thing], weight_limit: int) -> int:
    if len(genome) != len(things):
        raise ValueError("genome and things must be of the same length")

    weight = 0
    value = 0

    for i, thing in enumerate(things):
        if genome[i] == 1:
           weight += thing.weight
           value += thing.value

           if weight > weight_limit:
              return 0

    return value

def selection_pair(population: Population, fitness_func: FitnessFunc) -> Population:
    return choices(
        population = population,
        weights = [fitness_func(genome) for genome in population],
        k = 2
    ) 

def single_point_crossover(a: Genome, b: Genome) -> tuple[Genome]:  
    if len(a) != len(b):
        raise ValueError("Genomes a and b must be of the same length")

    length = len(a)
    if length < 2:
        return a, b

    p = randint(1, length - 1)
    return a[:p] + b[p:], b[:p] + a[p:]

def mutation(genome: Genome, num_mutations: int = 1, probability: float = 0.5) -> Genome:
    for _ in range(num_mutations):
        index = randrange(len(genome))
        genome[index] = genome[index] if random() > probability else abs(genome[index] - 1)
    return genome

def run_evolution(
        populate_func: PopulateFunc,
        fitness_func: FitnessFunc,
        fitness_limit: int,
        selection_func: SelectionFunc = selection_pair,
        crossover_func: CrossoverFunc = single_point_crossover,
        mutation_func: MutationFunc = mutation,
        generation_limit: int = 100,
) -> tuple[Population, int]:
    population = populate_func()
    
    for i in range(generation_limit):
        population = sorted(
            population,
            key = fitness_func,
            reverse = True
        )

        if fitness_func(population[0]) >= fitness_limit:
            break

        next_generation = population[:2]

        while len(next_generation) < len(population):
            parents = selection_func(population, fitness_func)
            offspring_a, offspring_b = crossover_func(parents[0], parents[1])
            offspring_a = mutation_func(offspring_a)
            offspring_b = mutation_func(offspring_b)
            next_generation += [offspring_a, offspring_b]

        population = next_generation
        
    population = sorted(
        population,
        key = fitness_func,
        reverse = True
        )
    return population, i
        
start = time.time()
population, generations = run_evolution(
    populate_func = lambda: generate_population(10, len(things)),
    fitness_func = lambda genome: fitness(genome, things, 3000),
    fitness_limit = 740,
    generation_limit = 100
)
end = time.time()

print(f"Time taken: {end - start} seconds")

def geome_to_things(genome: Genome, things: list[Thing]) -> list[Thing]:
    result = []
    for i, thing in enumerate(things):
        if genome[i] == 1:
            result += [thing.name]
    return result

print(f"Number of Generations: {generations}")
print(f"Best solution: {geome_to_things(population[0], things)}")
print(f"Best fitness: {fitness(population[0], things, 3000)}")