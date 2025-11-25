import os
import random
import time

def ensure_dir(path):  # Ensures the directory at 'path' exists 
    if not os.path.exists(path):  # Checks if the directory does not exist 
        os.makedirs(path)  # Creates the directory if it does not exist 

def generate_test_case(n, d, price_low, price_high, coupon_low, coupon_high):  # Generates a single test case with constraints 
    prices = [random.randint(price_low, price_high) for _ in range(n)]  # Generates a list of random prices within the given range 
    min_price = min(prices)  # Finds the minimum price in the list 
    valid_coupon_high = min(min_price - 1, coupon_high)  # Ensures the highest coupon is less than the minimum price 
    if valid_coupon_high < coupon_low:  # Checks if the adjusted coupon high is below the coupon low 
        valid_coupon_high = coupon_low  # Sets coupon high to coupon low if necessary 
    coupons = [random.randint(coupon_low, valid_coupon_high) for _ in range(n)]  # Generates coupons within the valid range 
    return prices, coupons  # Returns the generated prices and coupons 

def main():
    random.seed(time.time())  # Seeds the random number generator with the current time 
    output_dir = os.path.join("..\\data", "input", "random")  # Sets the output directory for generated files 
    ensure_dir(output_dir)  # Ensures the output directory exists 
    test_settings = [  # Defines test cases with varying sizes and difficulties 
        (10,        50),  # Small test case 
        (50,        200),  # Slightly larger test case 
        (200,       500),  # Medium test case 
        (1000,      2000),  # Larger test case 
        (5000,      10000),  # Even larger test case 
        (20000,     20000),  # Large test case with equal N and D 
        (50000,     500000),  # Large scale test case 
        (80000,     800000),  # Very large test case 
        (90000,     900000),  # Near maximum test case 
        (100000,    1000000),  # Maximum scale test case 
    ]
    for idx, (N, D) in enumerate(test_settings):  # Iterates through each test setting 
        price_low  = 10 + idx * 5  # Increases the minimum price as the index increases 
        price_high = 1000 + idx * 100000  # Increases the maximum price as the index increases 
        coupon_low  = 5  # Sets the minimum coupon value 
        coupon_high = 500 + idx * 80000  # Increases the maximum coupon value as the index increases 
        prices, coupons = generate_test_case(  # Generates prices and coupons for the current test case 
            N, D,
            price_low, price_high,
            coupon_low, coupon_high
        )
        file_path = os.path.join(output_dir, f"{idx}.in")  # Sets the file path for the current test case 
        with open(file_path, "w") as f:  # Opens the file for writing 
            f.write(f"{N} {D}\n")  # Writes the values of N and D 
            f.write(" ".join(str(x) for x in prices) + "\n")  # Writes the prices as a space-separated line 
            f.write(" ".join(str(x) for x in coupons) + "\n")  # Writes the coupons as a space-separated line 
        print(f"Generated random test case: {file_path}")  # Prints a message indicating the file was generated 

if __name__ == "__main__":
    main()
