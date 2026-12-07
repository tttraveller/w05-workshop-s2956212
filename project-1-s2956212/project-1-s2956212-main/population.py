import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(1)


def generate_pop(n_nodes=20, P=1000):
    '''
    Generate a population grid with total population P,
    randomly distributed across n_nodes nodes.
    
    Each person also has a random destination node.
    '''
    # Initialise a Numpy array
    pop_data = np.zeros((P, 2), dtype=int)
    split = P // 2

    # Generate random probabilities to distribute the population
    prob = rng.random(n_nodes)
    prob = prob / np.sum(prob, dtype=np.float64)

    # Randomly distribute a part of the population and destinations
    pop_data[:split, 0] = rng.choice(n_nodes, p=prob, size=split)
    pop_data[:split, 1] = rng.choice(n_nodes, p=rng.permutation(prob), size=split)

    # Distribute the other part around two hubs
    pop_data[split:, 0] = rng.binomial(n_nodes, p=0.3, size=P-split)
    pop_data[split:, 1] = rng.binomial(n_nodes, p=0.8, size=P-split)

    pop_data = pop_data % n_nodes

    # If the destination is the same as the residence, place the destination
    # a random number of nodes further away instead (~normally distributed)
    zero_travel = pop_data[:, 0] == pop_data[:, 1]
    if np.any(zero_travel):
        pop_data[zero_travel, 1] = (pop_data[zero_travel, 0] + rng.binomial(n_nodes-1, p=0.5, size=np.sum(zero_travel))) % n_nodes

    return pop_data


def display_population(pop_data, stop_config):
    '''
    Displays the population distribution along the tram line,
    and the popularity of different destination nodes.
    '''
    stop_config = np.array(stop_config, dtype=int)
    fig, ax = plt.subplots(3, 1, figsize=(12, 8), sharex=True, height_ratios=[1, 2, 2])
    n_nodes = len(stop_config)

    # Define colours
    colours = ['#e9cdeb', '#7b1f7b']

    # Draw the line
    ax[0].plot([0, n_nodes-1], [0, 0], color='black', linewidth=3)

    # Draw each marker individually to colour them based on the value
    for location, stop in enumerate(stop_config):
        ax[0].plot(location, 0,
                   marker='o',
                   markersize=20,
                   markerfacecolor=colours[stop],
                   markeredgecolor='black',
                   markeredgewidth=2,
                   linestyle='none')

    ax[0].set(xlim=[-0.5, n_nodes - 0.5], ylim=[-1, 1])
    ax[0].set_axis_off()

    # Add your plotting code here...
    nodes = np.arange(n_nodes)

    # draw the second sub-plot： population density
    res_num = np.bincount(pop_data[:,0],minlength=n_nodes)
    ax[1].bar(nodes, res_num, color="#3061B0",width=0.6, align='center')
    ax[1].set_title("Population density")
    ax[1].set_ylabel("Population")
    ax[1].grid(True,linestyle='--',alpha=0.3)

    # draw the third sub-plot: popularity of different destinations
    dest_num = np.bincount(pop_data[:,1],minlength=n_nodes)
    ax[2].bar(nodes, dest_num, color="#D93A3A", width=0.6, align='center')
    ax[2].set_title("Popularity of destinations")
    ax[2].set_ylabel("Number of visitors")
    ax[2].set_xlabel("Nodes")
    ax[2].set_xticks(nodes)
    ax[2].grid(True, linestyle='--', alpha=0.3)

    fig.tight_layout()
    return fig, ax


def calculate_travel_time(start_node, end_node, d, speed):
    """
    Calculates the travel time between two nodes at a constant speed.

    Parameters
    ------
    start_node : int
       the starting node position along the tram line
    end_node : int
       the ending node position along the tram line
    d : float (unit: metres)
       distance between two consecutive nodes
    speed : float (unit: metres per second)
       travel speed along the tram line

    Returns
    ------
    travel_time : float (unit: seconds)
       travel time between start_node and end_node
    """
    distance = abs(end_node - start_node) * d
    travel_time = distance / speed
    return travel_time


def find_nearest_stop(stop_config, node, direction):
    """
    Find the nearest stop node along the tram line.

    Parameters
    ------
    stop_config : np.array
       array of length n_nodes which represents the tram stops
    node : int
       index of the stop node
    direction : str ("left" or "right")
       direction of the travel tram line

    Returns
    ------
    int
       index of the nearest stop node along the tram line
    ------


    """
    stops = np.where(stop_config == 1)[0]
    distances = np.abs(stops - node)
    min_distance = np.min(distances)
    closest_stops = stops[distances==min_distance]
    if len(closest_stops) == 1:
        return closest_stops[0]
    elif len(closest_stops) == 2 and direction == "left":
        return closest_stops[0]
    elif len(closest_stops) == 2 and direction == "right":
        return closest_stops[1]

def takes_tram(stop_config, residence_node, destination_node, params, testing=False):
    """
    decide whether a person takes a tram or the car for the journey based on times

    Parameters
    ------
    stop_config : np.ndarray
       array of length n_nodes which represents the tram stops
    residence_node : int
       starting node position of the journey
    destination_node : int
       ending node position of the journey
    params : dict
       dictionary of the parameters containing 'd', 'car_speed','tram_speed','walk_speed', 't_stop'
    testing : bool
       If True, return the (will_take_tram, tram_time, car_time)

    Returns
    ------
    bool or tuple
       If testing is True, return the (will_take_tram, tram_time, car_time)
       If testing is False, returns bool indicating if person takes the tram.

    """
    d = params['d']
    car_speed = params['car_speed']
    tram_speed = params['tram_speed']
    walk_speed = params['walk_speed']
    t_stop = params['t_stop']

    # car travel time
    car_time = calculate_travel_time(residence_node, destination_node, d, car_speed)

    # travel direction
    if destination_node >= residence_node:
        direction = 'right'
    else:
        direction = 'left'

    # find the nearest stops for the residence and destination
    stop_res = find_nearest_stop(stop_config, residence_node, direction)
    stop_dest = find_nearest_stop(stop_config, destination_node, direction)

    # compute the tram journey time
    # walking overhead
    walk_time_res = calculate_travel_time(residence_node, stop_res, d, walk_speed)
    walk_dest = calculate_travel_time(stop_dest, destination_node, d, walk_speed)
    walk_total = walk_time_res+walk_dest

    #check whether or not the passenger rides the tram
    if stop_res == stop_dest:
        tram_ride_time = 0
        stop_delay = 0
    else:
        tram_ride_time = calculate_travel_time(stop_res,stop_dest, d, tram_speed)
        start_idx = min(stop_res, stop_dest)
        end_idx = max(stop_res, stop_dest)
        stop_num = np.sum(stop_config[start_idx:end_idx+1])
        stop_delay = (stop_num-1) * t_stop
    total_tram_time = walk_total + tram_ride_time + stop_delay

    # chose tram if tram journey time is shorter or equal to car
    will_take_tram = bool(total_tram_time <= car_time)

    if testing:
        return will_take_tram,total_tram_time,car_time
    return will_take_tram