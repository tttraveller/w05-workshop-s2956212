import genetic_algo as ga
import population as pop
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(1)


def calculate_fitness(stop_config, pop_data, params):
    '''
    Calculates the fitness of a given solution, by simulating transportation
    decisions for a randomly generated population based on total journey time.
    '''
    # Keep count of how many people choose to take the tram
    choose_tram = 0
    
    # Calculate the decision for each person
    for journey in pop_data:
        if pop.takes_tram(stop_config, journey[0], journey[1], params):
            choose_tram += 1

    # Return fitness as the proportion of people who take the tram with this configuration
    tram_users = choose_tram / pop_data.shape[0]
    return tram_users


def optimise_stops(random_solutions, pop_data, params, n_generations=10):
    '''
    Uses a genetic algorithm to evolve a solution to maximise tram users and apply the early stopping criteria.
    '''
    patience = 3
    tol = 1e-4
    generation = random_solutions
    n_solutions, n_nodes = generation.shape
    n_best = n_solutions // 2
    P = pop_data.shape[1]
    best_fitness_history = []
    no_improve_num = 0

    for gen in range(n_generations):

        print(f'Generation {gen}, {n_solutions} candidate solutions')

        # Calculate fitness for all candidate solutions in the current generation
        fitness = np.array([calculate_fitness(sol, pop_data, params) for sol in generation])
        current_best = np.max(fitness)
        print(f'Best fitness: {current_best:.2f}')
        if best_fitness_history and (current_best - np.max(best_fitness_history) < tol):
            no_improve_num += 1
        else:
            no_improve_num = 0
        best_fitness_history.append(current_best)
        if no_improve_num >= patience:
            print(f'Early termination at generation{gen}')
            break


        # Selection of parents with best fitness
        parents = ga.select_parents(generation, fitness, n_best)
        n_parents = parents.shape[0]

        # Crossover: form random pairs of parents
        parents_A = parents
        parents_B = rng.permutation(parents)

        # Breed 2 children from each pair of parents with random crossover point
        c = rng.integers(0, n_nodes-1, size=n_parents)
        new_generation = np.zeros((n_parents*2, n_nodes))
        for i in range(0, n_parents, 2):
            new_generation[i], new_generation[i+1] = ga.crossover(parents_A[i], parents_B[i], c[i])

        # Mutation (on average 1 per solution)
        ga.mutation(new_generation, p=1/n_nodes)

        # Eliminate solutions which have fewer than 2 stops
        new_generation = new_generation[np.sum(new_generation, axis=1) >= 2]

        # Put the two generations together so we can also preserve the best parents
        generation = np.concatenate([parents, new_generation])

        # Stop the loop if we ran out of valid solutions
        if not np.any(generation):
            return None, None

        # Keep only unique solutions,
        # stop the loop if we only have one unique solution left
        generation = np.unique(generation, axis=0)
        if generation.shape[0] == 1:
            break

        n_solutions = generation.shape[0]

    # Calculate the fitness of the solutions in the final generation,
    # return the one with highest fitness (and the % of people taking the tram)
    fitness = np.array([calculate_fitness(sol, pop_data, params) for sol in generation])
    max_fitness_index = np.argmax(fitness)
    return generation[max_fitness_index].astype(int), fitness[max_fitness_index]
