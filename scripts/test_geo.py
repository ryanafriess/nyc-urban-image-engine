from src.matching.geo import haversine_distance, heading_difference

def main():
    distance = haversine_distance(40.7128, -74.0060, 34.0522, -118.2437)
    print(f"Haversine distance between NYC and LA: {distance:.2f} meters")
    
    distance = haversine_distance(40.7128, -74.0060, 40.730610, -73.935242)
    print(f"Haversine distance between two points in NYC: {distance:.2f} meters")
    
    assert haversine_distance(0, 0, 0, 0) == 0.0
    
    assert heading_difference(0, 0) == 0
    assert heading_difference(350, 10) == 20
    assert heading_difference(10, 350) == 20
    assert heading_difference(0, 180) == 180
    assert heading_difference(359, 1) == 2
    assert heading_difference(90, 270) == 180
    assert heading_difference(0, 360) == 0
    
    print("All geo tests passed!")

if __name__ == "__main__":
    main()
    