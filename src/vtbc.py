"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    This is the user interface section of the program. It is the main file and cordnaties the prameters and how they are sent to the other programs. 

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


from read_write import read_file
from file_writer import main_file_write
import argparse

def parse_args():
    # Start of Claude code
    """
    Define the command-line options for the program and parse them.

    Builds an argparse parser (program name "vtbc") with the input file
    name and the optional flags that control how the testbench is written,
    then parses sys.argv.

    Options:
        filename (positional): Input file to process.
        --version: Prints the program version and exits.
        --tbn: Adds "_tb" to every port name in the testbench.
        --output, -o: Output file name without extension. Defaults to None,
            which means "tb_" + the input file name is used.
        --time, -ti: Timescale unit for the `timescale line. Defaults to
            False (no timescale written).
        --precision, -p: Timescale precision. Defaults to "1ns".
        --testc, --tc: Adds test-case tracking variables (num_tests and
            num_passed).
        --log, -l: Prints all parsed arguments and the file data.

    Returns:
        argparse.Namespace: The parsed arguments, with attributes filename,
        tbn, output, time, precision, testc, and log.
    """
    # End of Claude code
    
    #descriping the different flags and the values to pass with them along with the help for the user
    parser = argparse.ArgumentParser(
        prog="vtbc",
        description="Adds basic verilog test bench information"
    )
    
    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s 1.0.0"
    )
    
    parser.add_argument(
        "filename",
        help="Input file to process"
    )
    
    parser.add_argument(
        "--tbn",
        action="store_true",
        help="adds tb to every variable"
    )
    
    parser.add_argument(
        "--output", "-o",
        default = None,
        help="Specify the output filename default tb_(your file name). Auto adds the file extension .sv"
    )

    parser.add_argument(
        "--time", "-ti",
        default = False,
        help="Adds time_unit varibles the value following it is what time scale. It requires a time scale to be choosen, possible options s, ms, us, ns, ps, or fs. Has to have number infront of choose."
    )

    parser.add_argument(
        "--precision", "-p",
        default = "1ns",
        help="Adds precision varibles the value following it is what precision for time. Possible options s, ms, us, ps, or fs"
    )

    parser.add_argument(
        "--testc", "--tc",
        action="store_true",
        help="Adds variables for tracking testcases and how many passes versus how many do not"
    )

    parser.add_argument(
        "--log", "-l",
        action="store_true",
        help="Displays the all the arguments passed into the parser and the data in the file"
    )
    return parser.parse_args()

def main():
    # Start of Claude code
    """
    Run the program: parse arguments, read the input file, and write the testbench.

    Gets the command-line arguments, reads the input file with read_file,
    and keeps asking for a file name until valid file data is returned.
    The file data and options are then passed to main_file_write, which
    creates the output file.

    Returns:
        None
    """
    # End of Claude code
    args = parse_args()
    name = [args.filename] #done this way so that the program that reads the file returns the right file name
    file_data = read_file(name)

    #making sure the file data is not emepty
    while file_data is None:
        print("Error: No file data was returned. Tab as a shortcut does not work here")
        name[0] = input("Input file name: ")
        file_data = read_file(name)
        
    #passing the values to the functions that will write the output file
    main_file_write(file_data, filename = name[0],
                    tb_add = args.tbn, output_file = args.output,
                    time = args.time,
                    precision = args.precision,
                    testcases = args.testc,
                    log = args.log)
    
if __name__ == "__main__":
    main()