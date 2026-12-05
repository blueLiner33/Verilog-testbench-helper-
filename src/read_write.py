"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    This program has the main file read and write functions. It also has helper functions that are involved in the read and write functions or other parts of the overall program.

Assignment Information:
    Assignment:     10.2.1 Final Project
    Team ID:        LC5 - 18
    Author:         Jack Albers, albers11@purdue.edu 
                    
    Date:           12/10/2026

Contributors: Claude AI
    
    My contributor(s) helped me:
    [ ] understand the assignment expectations without
        telling me how they will approach it.
    [ ] understand different ways to think about a solution
        without helping me plan my solution.
    [ ] think through the meaning of a specific error or
        bug present in my code without looking at my code.
    Note that if you helped somebody else with their code, you
    have to list that person as a contributor here as well.

Academic Integrity Statement:
    I have not used source code obtained from any unauthorized
    source, either modified or unmodified; nor have I provided
    another student access to my code.  The project I am
    submitting is my own original work.
"""

from pathlib import Path
from thefuzz import fuzz

def read_file(passed_file):
    # Start of Claude code
    """
    Read a text file, clean its lines, and return them as a list.

    Strips leading whitespace and trailing newlines from each line, removes
    anything after a "//" comment marker, and skips blank lines. If the file
    is not found, suggests the closest matching .sv files in the current
    directory and asks the user to confirm. If the file is empty, prompts for
    a new file name.

    Args:
        passed_file (list): A list whose first element is the file name/path.
            Element 0 is updated in place to the file name that was
            actually read.

    Returns:
        list[str] | None: The cleaned, non-empty lines of the file, or None
        if the file could not be read (no match found, permission error,
        other OS error) or the user quits at the empty-file prompt.
    """
    # End of Claude code
    words = []
    file = passed_file[0]
    try: 
        #able to read the file
        with open(str(file), "r", encoding="utf-8") as this_file:
                for line in this_file:
                    clean_line = line.rstrip("\r\n").lstrip()
                    if(clean_line.find("//") != -1):
                        clean_line = clean_line.split("//", 1)[0]
                    if(clean_line != ''):
                        words.append(clean_line)
        passed_file[0] = str(file)
    except FileNotFoundError:

        notit = []
        closest = find_close(file, notit)

        #helping the user if they made a spelling error
        while closest != 0:
            choice = input(f"Did you mean {closest}? ").lower()

            while choice not in ['y', 'n', 'yes', 'no']:
                choice = input("Not valid choice. Try again: ").lower()

            if choice in ['y', 'yes']:
                passed_file[0] = closest
                return read_file(passed_file)

            else:
                notit.append(closest)
                closest = find_close(file, notit)

        print("No more files found")
        return
            
    except PermissionError:
        print(f"Error: Permission denied to read {file}.")
        return
        
    except OSError as e:
        print(f"File error occurred: {e}")
        return

    #handles file being empty
    if len(words) == 0:
        while len(words) == 0:
            print("\nFile appears to be empty.")

            new_choice = input("Enter new file name (or 'q' to quit): ")

            if new_choice.lower() == 'q':
                return

            passed_file[0] = new_choice
            words = read_file(passed_file)

            if words is None:
                return

    return words

def write_file(file, text):
    # Start of Claude code
    """
    Append text to a file, handling write errors.

    Opens the file in append mode with UTF-8 encoding and writes the text.
    Prints an error message instead of raising if permission is denied or
    another OS error occurs.

    Args:
        file (str | Path): The path of the file to append to.
        text (str): The text to write to the file.

    Returns:
        None
    """
    # End of Claude code
    
    #trys to write to file and catchs errors
    try:
        with open(file, "a", encoding="utf-8") as file:
            file.write(text)
                
    except PermissionError:
        print(f"Error: Permission denied to write to {file}")
    except OSError as e:
        print(f"File error occurred: {e}")    
            
def find_close(file_name, notIt):
    # Start of Claude code
    """
    Find the .sv file in the current directory whose name best matches a given name.

    Uses fuzzy string matching (fuzz.ratio) to compare file_name against
    every .sv file in the current working directory, skipping any names
    that were already rejected.

    Args:
        file_name (str): The file name the user originally entered.
        notIt (list of strings): What the file name cannot be.
            user has already declined).

    Returns:
        str | int: The name of the closest matching file, or 0 if no
        remaining file matches.
    """
    # End of Claude code
    
    directory = Path.cwd()
    closest = "Error: no files found"
    match = 0

    #finding all files that might be relavant
    files = [f for f in directory.glob("*.sv") if f.is_file()]

    #findest the best match
    for check_file in files:

        if match < fuzz.ratio(str(file_name), str(check_file.name)) and str(check_file.name) not in notIt:
            match = fuzz.ratio(str(file_name), str(check_file.name))
            closest = check_file.name

    if match == 0:
        return 0
        
    return closest

def findSpace(word):
    # Start of Claude code
    """
    Find the index of the second space in a string.

    Args:
        word (str): The string to search.

    Returns:
        int: The index of the second space if there is one; otherwise the
        index of the first space; or -1 if the string has no spaces.
    """
    # End of Claude code
    
    first = word.find(' ')
    second = word.find(' ', first + 1)

    return second if second != -1 else first
    