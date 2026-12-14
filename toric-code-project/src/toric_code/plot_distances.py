from toric_code.distances import plot_distances, calculate_distances

betas = range(10)

geometries = [
        (4, 4),
        (1, 6),
        (1, 7),
        (1, 8),
        (1, 9),
    ]

distances = calculate_distances(geometries, betas)

plot_distances(geometries, betas, distances)
