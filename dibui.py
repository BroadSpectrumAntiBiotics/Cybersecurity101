#Dictionary builder.
#Plans:
#Rule based creations + prioritizing.

import string
import random
import regex as re
import sys

list_of_results = []

def help():
    print(
"""
Usage: dibui.py [OPTIONS]

A tool to generate permutations of input arguments and filter them based on rules.

Options:
    --help          Show this help message and exit.

Rules (to be entered when prompted):
    length <n>      Include only results with exact length <n>.
        bypasses minlen and maxlen if used.

    minlen <n>      Include only results with a minimum length of <n>.
    maxlen <n>      Include only results with a maximum length of <n>.
    startswith <s>  Include only results that start with <s>.
    endswith <s>    Include only results that end with <s>.
    contains <s>    Include only results that contain <s>.

    regex <p>       Include only results that match the regex pattern <p>.
        DON'T USE SPACES IN REGEX(still in development).

    exclude <s>     Exclude results that contain <s>.
        removes the specific string from the results, not the whole result.

Examples:
    1. Generate permutations of "abc" and "123":
       $ python dibui.py abc 123

    2. Generate permutations with a length of 4:
       $ python dibui.py abc 123
       Enter rules: length 4

    3. Generate permutations starting with "a":
       $ python dibui.py abc 123
       Enter rules: startswith a

    4. Generate permutations matching regex "a.*3":
       $ python dibui.py abc 123
       Enter rules: regex a.*3

Notes:
    - Rules can be combined, e.g., "minlen 3 maxlen 5 startswith a".
    - Results are saved to "results.txt".
""")
    sys.exit(0)


system_arguments = sys.argv[1:]  # Get command-line arguments excluding the script name
arguments_inital = " ".join(system_arguments) if not "--help" in system_arguments else help()# Join them into a single string
rules_input = input("Enter rules, separated via empty space(if you don't know how to, type \"dibui.py --help\"): ")

if not arguments_inital:
    print("No arguments provided. Exiting.")
    sys.exit(1)

if not rules_input:
    print("No rules provided. Running vanilla form...")




arguments = arguments_inital.split(" ")

def base_gen(arguments_copy, temp=""):
    # Add the current permutation (partial or complete) to the results
    if temp:  # Avoid adding empty strings
        list_of_results.append(temp)
    
    # Base case: if no arguments are left, stop recursion
    if not arguments_copy:
        return
    
    # Recursive case: generate permutations
    for argument in arguments_copy:
        new_temp = temp + argument
        new_arguments_copy = arguments_copy[:]
        new_arguments_copy.remove(argument)
        base_gen(new_arguments_copy, new_temp)

def rules(list_of_results):
    try:
        if "startswith" in rules_input:
            startswith = re.search(r'startswith (\S+)', rules_input).group(1) # type: ignore
            list_of_results[:] = [result for result in list_of_results if result.startswith(startswith)]
        if "endswith" in rules_input:  
            endswith = re.search(r'endswith (\S+)', rules_input).group(1) # type: ignore
            list_of_results[:] = [result for result in list_of_results if result.endswith(endswith)]
        if "contains" in rules_input:
            contains = re.search(r'contains (\S+)', rules_input).group(1) # type: ignore
            list_of_results[:] = [result for result in list_of_results if contains in result]
        if "regex" in rules_input:
            regex_pattern = re.search(r'regex (\S+)', rules_input).group(1) # type: ignore
            list_of_results[:] = [result for result in list_of_results if re.search(regex_pattern, result)]
        if "exclude" in rules_input:
            exclude = re.search(r'exclude (\S+)', rules_input).group(1) # type: ignore
            list_of_results[:] = [result.replace(exclude, '') for result in list_of_results ]
        
    except:
        print("Error in applying rules. Please check documentation.")
        sys.exit(1)

base_gen(arguments)
rules(list_of_results)


with open("results.txt", "w") as f:
    for result in list_of_results:
        f.write(result + "\n")
