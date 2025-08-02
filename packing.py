from math import floor

def get_orientations(dim):
    l, w, h = dim
    return [
        (l, w, h),
        (l, h, w),
        (w, l, h),
        (w, h, l),
        (h, l, w),
        (h, w, l),
    ]

def generate_box_positions(nx, ny, nz, pl, pw, ph):
    boxes = []
    for z in range(nz):
        for y in range(ny):
            for x in range(nx):
                boxes.append({
                    "x": x * pl,
                    "y": y * pw,
                    "z": z * ph
                })
    return boxes

def find_best_layout(product, carton):
    orientations = get_orientations((product.length, product.width, product.height))
    best = {
        "units": 0,
        "orientation": None,
        "layout": None,
        "utilization": 0,
        "boxes": []
    }

    carton_volume = carton.length * carton.width * carton.height
    for idx, (pl, pw, ph) in enumerate(orientations):
        nx = floor(carton.length / pl)
        ny = floor(carton.width / pw)
        nz = floor(carton.height / ph)
        total_units = nx * ny * nz
        used_volume = total_units * pl * pw * ph
        utilization = round((used_volume / carton_volume) * 100, 2)

        if total_units > best["units"]:
            box_positions = generate_box_positions(nx, ny, nz, pl, pw, ph)
            best.update({
                "units": total_units,
                "orientation": {"length": pl, "width": pw, "height": ph},
                "layout": {"x": nx, "y": ny, "z": nz},
                "utilization": utilization,
                "boxes": box_positions
            })

    return best
