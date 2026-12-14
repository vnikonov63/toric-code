from toric_code.distances import plot_distances, calculate_distances

betas = range(5)

geometries = [
        (5, 5),
        (1, 5),
        (2, 5),
        (3, 5),
        (4, 5),
    ]

distances = calculate_distances(geometries, betas)

plot_distances(geometries, betas, distances)
