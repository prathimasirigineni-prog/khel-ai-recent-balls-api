def get_last_balls(balls: list, count: int = 6):
    if not balls:
        return []

    return balls[-count:]