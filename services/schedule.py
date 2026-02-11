def generate_schedule(area, floors):
    total_area = area * floors

    # Base duration logic (simple estimation)
    base_weeks = max(8, int(total_area / 400))

    phases = [
        "Site Preparation & Excavation",
        "Foundation Work",
        "Ground Floor Structure",
        "Upper Floor Structure",
        "Roof Slab Casting",
        "Brickwork & Internal Walls",
        "Plumbing & Electrical Rough Work",
        "Plastering",
        "Flooring",
        "Painting",
        "Finishing & Handover"
    ]

    schedule = {}
    week = 1

    for phase in phases:
        schedule[f"Week {week}"] = phase
        week += 1

    return {
        "estimated_total_weeks": base_weeks,
        "estimated_total_days": base_weeks * 7,
        "phase_schedule": schedule
    }
