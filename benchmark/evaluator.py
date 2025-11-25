#!/usr/bin/env python3

import os  # Provides functions for interacting with the operating system 
import subprocess  # Allows running external commands and programs 
import time  # Used for measuring execution time 
import json  # For reading and writing JSON files 
import glob  # For file pattern matching 
import shutil  # Used for file operations (not used here) 
import sys  # Provides access to system-specific parameters (not used here) 
import math  # Provides mathematical functions (not used here) 
import heapq  # Implements heap queue algorithms for priority queues 

ROOT = "."  # Root directory path 
SRC = os.path.join("..\\code", "src", "main.c")  # Path to C source file 
BIN_DIR = os.path.join("..\\code", "bin")  # Directory to store compiled binary 
BIN_PATH = os.path.join(BIN_DIR, "main")  # Path to compiled executable 

INPUT_DIR = os.path.join("..\\data", "input")  # Directory containing input files 
OUTPUT_DIR = os.path.join("..\\data", "output")  # Directory for output files 

LOG_DIR = os.path.join("log")  # Directory for log files 
os.makedirs(LOG_DIR, exist_ok=True)  # Create log directory if it doesn't exist 

os.makedirs(BIN_DIR, exist_ok=True)  # Ensure binary directory exists 
os.makedirs(OUTPUT_DIR, exist_ok=True)  # Ensure output directory exists 
os.makedirs(os.path.join(OUTPUT_DIR, "sample"), exist_ok=True)  # Create sample output dir 
os.makedirs(os.path.join(OUTPUT_DIR, "random"), exist_ok=True)  # Create random output dir 

def compile_c():  # Compiles the C source code into an executable 
    if not os.path.exists(SRC):  # Check if source file exists 
        raise FileNotFoundError(f"Source {SRC} not found.")  # Raise error if missing 
    cmd = ["gcc", "-O2", "-std=c11", SRC, "-o", BIN_PATH]  # GCC compile command 
    print("Compiling:", " ".join(cmd))  # Print compilation command 
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)  # Run compile 
    if r.returncode != 0:  # Check if compilation failed 
        print("Compilation failed:")  # Print error message 
        print(r.stderr)  # Print compiler error output 
        raise RuntimeError("Compilation error")  # Raise runtime error 
    print("Compiled to", BIN_PATH)  # Notify successful compilation 

def run_exe_on_file(infile, outfile):  # Runs the compiled executable on a given input file 
    with open(infile, "r") as fin, open(outfile, "w") as fout:  # Open input and output files 
        start = time.perf_counter()  # Start timing 
        r = subprocess.run([BIN_PATH], stdin=fin, stdout=fout, stderr=subprocess.PIPE, text=True)  # Run executable 
        end = time.perf_counter()  # End timing 
    elapsed = end - start  # Calculate elapsed time 
    if r.returncode != 0:  # Check if executable returned error 
        raise RuntimeError(f"Executable returned non-zero status on {infile}: {r.stderr}")  # Raise error 
    return elapsed  # Return elapsed time 

def read_input(path):  # Reads and parses input data from a file 
    with open(path, "r") as f:  # Open input file 
        data = f.read().strip().split()  # Read and split file content 
    if not data:  # Check for empty input 
        raise ValueError("Empty input")  # Raise error if input is empty 
    it = iter(data)  # Create iterator over input data 
    N = int(next(it))  # Number of items 
    D = int(next(it))  # Budget or limit 
    prices = [int(next(it)) for _ in range(N)]  # List of prices 
    coupons = [int(next(it)) for _ in range(N)]  # List of coupons 
    return N, D, prices, coupons  # Return parsed values 

def reference_solver(N, D, prices, coupons):  # Reference solution in Python 
    prices_sorted = sorted(prices)  # Sort prices in ascending order 
    coupons_sorted = sorted(coupons, reverse=True)  # Sort coupons descending 
    taken = [0] * N  # Track how many times each item is taken 
    heap = []  # Initialize heap for priority queue 
    for j in range(N):  # For each item 
        cost = prices_sorted[j] - coupons_sorted[0] if N >= 1 else prices_sorted[j]  # Calculate cost with best coupon 
        if cost < 0: cost = 0  # Ensure cost is non-negative 
        heapq.heappush(heap, (cost, j))  # Add to heap 
    remaining = D  # Remaining budget 
    total_items = 0  # Number of items bought 
    while heap:  # While there are items in the heap 
        cost, j = heapq.heappop(heap)  # Get item with lowest cost 
        if cost > remaining:  # If can't afford, stop 
            break  # Exit loop 
        remaining -= cost  # Deduct cost from budget 
        taken[j] += 1  # Increment count for this item 
        total_items += 1  # Increment total items bought 
        t = taken[j] + 1  # Next coupon index 
        if t <= N:  # If more coupons available 
            next_cost = prices_sorted[j] - coupons_sorted[t - 1]  # Calculate next cost 
        else: 
            next_cost = prices_sorted[j]  # No coupon left 
        if next_cost < 0: next_cost = 0  # Ensure non-negative 
        heapq.heappush(heap, (next_cost, j))  # Push back to heap 
    return total_items, remaining  # Return results 

def process_all():  # Processes all input files and logs results 
    records = []  # List to store results for each file 
    total_start = time.perf_counter()  # Start total timing 
    for sub in ["sample", "random"]:  # For both sample and random inputs 
        in_dir = os.path.join(INPUT_DIR, sub)  # Input directory for this type 
        out_dir = os.path.join(OUTPUT_DIR, sub)  # Output directory for this type 
        if not os.path.isdir(in_dir):  # Skip if input dir doesn't exist 
            continue  # Move to next type 
        files = sorted(glob.glob(os.path.join(in_dir, "*.in")))  # Get all .in files 
        for infile in files:  # For each input file 
            fname = os.path.basename(infile)  # Get file name 
            outfile = os.path.join(out_dir, fname.replace(".in", ".out"))  # Output file path 
            print("Running on", infile)  # Print current file 
            t_elapsed = run_exe_on_file(infile, outfile)  # Run executable and time it 
            with open(outfile, "r") as f:  # Open output file 
                out_text = f.read().strip()  # Read output text 
            N, D, prices, coupons = read_input(infile)  # Read input for reference solver 
            ref_items, ref_rem = reference_solver(N, D, prices, coupons)  # Get reference output 
            try: 
                parts = out_text.split()  # Split output text 
                if len(parts) >= 2:  # Check if output has at least two values 
                    items = int(parts[0])  # Parse number of items 
                    rem = int(parts[1])  # Parse remaining budget 
                    correct = (items == ref_items and rem == ref_rem)  # Check correctness 
                else: 
                    items = None  # Mark as invalid 
                    rem = None  # Mark as invalid 
                    correct = False  # Mark as incorrect 
            except Exception as e:  # Handle parsing errors 
                items = None  # Mark as invalid 
                rem = None  # Mark as invalid 
                correct = False  # Mark as incorrect 

            rec = {  # Record for this file 
                "input_file": infile,  # Input file path 
                "output_file": outfile,  # Output file path 
                "exe_output": out_text,  # Output from executable 
                "ref_output": f"{ref_items} {ref_rem}",  # Reference output 
                "items": items,  # Parsed items 
                "remaining": rem,  # Parsed remaining 
                "time_seconds": t_elapsed,  # Execution time 
                "correct": correct  # Correctness flag 
            } 
            records.append(rec)  # Add record to list 
            print(f" -> time {t_elapsed:.6f}s, correct: {correct}")  # Print result 

    total_end = time.perf_counter()  # End total timing 
    log = {  # Log summary 
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()),  # Current time 
        "total_time_seconds": total_end - total_start,  # Total elapsed time 
        "records": records  # All file records 
    } 
    logname = os.path.join(LOG_DIR, f"eval_log_{int(time.time())}.json")  # Log file name 
    with open(logname, "w") as f:  # Open log file for writing 
        json.dump(log, f, indent=2)  # Write log as JSON 
    print("Saved log to", logname)  # Notify log saved 
    return logname  # Return log file path 

if __name__ == "__main__": 
    compile_c()  # Compile the C source code 
    rand_dir = os.path.join(INPUT_DIR, "random")  # Path to random input directory 
    if not os.path.exists(rand_dir) or len(os.listdir(rand_dir)) < 10:  # Check for random inputs 
        print("Random inputs missing or insufficient; try running generator.py first.")  # Warn user 
        print("You can run: python3 benchmark/generator.py")  # Suggest command 
    logpath = process_all()  # Process all input files 
    print("Evaluation finished. Log:", logpath)  # Print completion message 
