import numpy as np

rng = np.random.default_rng(1)


def generate_random_solutions(n_nodes=20, n_solutions=512, density=0.2):
    '''
    Generate a pool of n_solutions random solutions to start our algorithm,
    with a grid of n_nodes nodes.
    '''
    # Generate n_solutions random solutions of 0s and 1s, with different probabilities for 0 or 1
    solutions = rng.choice([0, 1], size=(n_solutions, n_nodes), p=[1-density, density])

    # Ensure that all solutions have at least 2 tram stops
    invalid = np.sum(solutions, axis=1) < 2
    while np.any(invalid):
        solutions[invalid] = rng.choice([0, 1], size=(np.sum(invalid), n_nodes), p=[1-density, density])
        invalid = np.sum(solutions, axis=1) < 2

    return solutions


def crossover(parent_A, parent_B, c):
    """
    Combine two parents solutions to produce the child solution by swapping their segments starting from index c.

    Parameters
    ------
    parent_A : np.ndarray
       numpy vector which represents the first parent solution
    parent_B : np.ndarray
       numpy vector which represents the second parent solution
    c : int
       index of the crossover point

    Returns
    ------
    child_A : np.ndarray
    numpy vector which represents the first child solution
    child_B : np.ndarray
    numpy vector which represents the second child solution
    """
    child_A = np.concatenate([parent_A[:c], parent_B[c:]], axis=0)
    child_B = np.concatenate([parent_B[:c], parent_A[c:]], axis=0)
    return child_A, child_B


def mutation(generation, p=0.05):
    """
    Mutate candidate the solution in-place by flipping node values (from 0 to 1 or from 1 to 0) with
    probability p.

    Parameters
    ------
    generation : np.ndarray
       A 2D numpy array of shape (n_solutions, n_nodes) which contains candidate solutions
    p : float
       probability of mutation

    Returns
    ------
    None
    """
    # randomly generate a float matrix which has the same shape with generation
    flip = rng.random(generation.shape) < p
    # flip the node values
    generation[flip] = 1 - generation[flip]


def select_parents(generation, fitness, n_best):
    """
    Select the n_best candidate solutions according to the fitness values

    Parameters
    ------
    generation : np.ndarray
       A 2D numpy array of shape (n_solutions, n_nodes) which contains candidate solutions
    fitness : np.ndarray
       1d numpy array which contains fitness for each solution
    n_best : int
       the number of best solutions to select

    Returns
    ------
    parents : np.ndarray
    A 2D array of shape (n_best,n_nodes) which contains the selected parents solutions
    """
    best_indices = np.argsort(fitness)[::-1][:n_best]
    parents = generation[best_indices]
    return parents
