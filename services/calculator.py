def calculate_workers(area, floors):
    total_area = area * floors

    masons = max(1, int(total_area / 150))
    helpers = masons * 2
    steel_workers = max(1, int(total_area / 500))
    carpenters = max(1, int(total_area / 400))
    supervisors = max(1, floors)

    return {
        "masons": masons,
        "helpers": helpers,
        "steel_workers": steel_workers,
        "carpenters": carpenters,
        "supervisors": supervisors,
        "total_workers": masons + helpers + steel_workers + carpenters + supervisors
    }


def calculate_materials(area, floors):
    total_area = area * floors

    cement_bags = int(total_area * 0.4)
    steel_kg = int(total_area * 4)
    sand_cft = int(total_area * 3)
    water_liters = int(total_area * 20)

    return {
        "cement_bags": cement_bags,
        "steel_kg": steel_kg,
        "sand_cft": sand_cft,
        "water_liters": water_liters
    }


def calculate_cost(area, floors):
    total_area = area * floors

    labor_cost = total_area * 1200
    material_cost = total_area * 1800
    overhead = total_area * 300

    total_cost = labor_cost + material_cost + overhead

    return {
        "labor_cost": labor_cost,
        "material_cost": material_cost,
        "overhead": overhead,
        "total_cost": total_cost,
        "cost_per_sq_yard": int(total_cost / total_area)
    }
