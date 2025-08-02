import pandas as pd
import numpy as np
import random
import os

countries = ['USA', 'Canada', 'UK']
states = {
    'USA': ['California', 'Texas', 'New York'],
    'Canada': ['Ontario', 'Quebec', 'British Columbia'],
    'UK': ['England', 'Scotland', 'Wales']
}
cities = {
    'California': ['Los Angeles', 'San Francisco', 'San Diego'],
    'Texas': ['Houston', 'Dallas', 'Austin'],
    'New York': ['New York City', 'Buffalo', 'Rochester'],
    'Ontario': ['Toronto', 'Ottawa', 'Hamilton'],
    'Quebec': ['Montreal', 'Quebec City', 'Laval'],
    'British Columbia': ['Vancouver', 'Victoria', 'Kelowna'],
    'England': ['London', 'Manchester', 'Liverpool'],
    'Scotland': ['Edinburgh', 'Glasgow', 'Aberdeen'],
    'Wales': ['Cardiff', 'Swansea', 'Newport'],
}
neighborhoods = ['Downtown', 'Suburb', 'Uptown', 'Riverside', 'Old Town']
flooring_types = ['Hardwood', 'Carpet', 'Tile', 'Laminate']
kitchen_types = ['Modern', 'Traditional', 'Open', 'Compact']
air_conditionings = ['Central', 'Window', 'None']
heatings = ['Central', 'Electric', 'Gas', 'None']

def generate_house(idx):
    country = random.choice(countries)
    state = random.choice(states[country])
    city = random.choice(cities[state])
    zip_code = random.randint(10000, 99999)
    neighborhood = random.choice(neighborhoods)
    bedrooms = random.randint(1, 6)
    bathrooms = np.round(np.random.uniform(1, bedrooms + 1), 1)
    square_feet = random.randint(600, 5000)
    lot_size = np.round(np.random.uniform(0.05, 1.5), 2)
    year_built = random.randint(1950, 2023)
    age = 2025 - year_built
    garage_spaces = random.randint(0, 3)
    flooring_type = random.choice(flooring_types)
    kitchen_type = random.choice(kitchen_types)
    air_conditioning = random.choice(air_conditionings)
    heating = random.choice(heatings)
    distance_to_city_center = np.round(np.random.uniform(0.5, 30), 1)

    base = 50000
    price = (base +
             bedrooms * 35000 +
             bathrooms * 20000 +
             square_feet * 120 +
             garage_spaces * 10000 +
             (1.5 - lot_size) * 5000 +
             (30 - distance_to_city_center) * 1000 +
             (0 if air_conditioning == 'None' else 5000) +
             (0 if heating == 'None' else 3000) +
             (5000 if flooring_type == 'Hardwood' else 0) +
             (3000 if kitchen_type == 'Modern' else 0) -
             age * 500 +
             random.randint(-10000, 10000)
    )
    price = max(price, 60000)  # Ensure reasonable minimum

    return {
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "square_feet": square_feet,
        "lot_size": lot_size,
        "year_built": year_built,
        "age": age,
        "garage_spaces": garage_spaces,
        "flooring_type": flooring_type,
        "kitchen_type": kitchen_type,
        "air_conditioning": air_conditioning,
        "heating": heating,
        "country": country,
        "state": state,
        "city": city,
        "zip_code": zip_code,
        "neighborhood": neighborhood,
        "distance_to_city_center": distance_to_city_center,
        "price": np.round(price, 2)
    }

def generate_dataset(n=2000, output_path="data/synthetic_housing.csv"):
    data = [generate_house(i) for i in range(n)]
    df = pd.DataFrame(data)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Synthetic dataset with {n} samples saved to {output_path}")

if __name__ == "__main__":
    generate_dataset(n=2000, output_path="data/synthetic_housing.csv")