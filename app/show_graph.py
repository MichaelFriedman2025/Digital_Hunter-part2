import matplotlib.pyplot as plt

def get_coords_and_create_image(coords):
    if len(coords) == 1:
        x,y = coords[0]
        plt.plot(x, y, marker='o', color='red', markersize=8, label='Point')
    elif len(coords) > 1:
        x_coords,y_coords= zip(*coords)
        plt.plot(x_coords, y_coords, color='blue', linewidth=2, label='Path')
        plt.scatter(x_coords[0],y_coords[0], color='green', s=30)
        plt.scatter(x_coords[1:-2],y_coords[1:-2], color='gray', s=30)
        plt.scatter(x_coords[-1],y_coords[-1], color='red', s=30)
    plt.title("movment of entity")
    plt.xlabel("lat")
    plt.ylabel("lon")
    path_image = "coords.png"
    plt.savefig(path_image)
    return path_image


    