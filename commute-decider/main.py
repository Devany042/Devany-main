def can_commute(distance_mi, is_raining, has_bike, has_car, has_ride_share_app):
    if not distance_mi:
        return False, "No distance entered"
    elif distance_mi <= 1:
        return not is_raining, "Walk" if not is_raining else "Too far to walk in rain"
    elif distance_mi <= 6:
        return has_bike and not is_raining, "Bike"
    else:
        return has_car or has_ride_share_app, "Car / Ride-share"

def main():
    distance_mi = float(input("Distance in miles: "))
    is_raining = input("Is it raining? (y/n): ").lower() == "y"
    has_bike = input("Do you have a bike? (y/n): ").lower() == "y"
    has_car = input("Do you have a car? (y/n): ").lower() == "y"
    has_ride_share_app = input("Do you have a ride-share app? (y/n): ").lower() == "y"

    possible, method = can_commute(distance_mi, is_raining, has_bike, has_car, has_ride_share_app)

    if possible:
        print(f"✅ You can commute by {method}")
    else:
        print(f"❌ Commuting is not possible - {method}")

if __name__ == "__main__":
    main()
