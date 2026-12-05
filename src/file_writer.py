"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    The program actually writes to a file line by line and based on the flags determines what to write. 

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

from read_write import write_file, findSpace

def main_file_write(filedata, **kwargs):
    # Start of Claude code
    """
    Generate a SystemVerilog testbench file from the contents of a module file.

    Scans the cleaned lines in filedata for input/output port declarations,
    then writes a testbench to the output file line by line (using write_file).
    The output depends on which options are passed in kwargs: an optional
    timescale line, a module wrapper, one declaration per port, optional
    test-counter variables, the DUT instantiation, and an initial block that
    sets up waveform dumping and closes the module.

    Args:
        filedata (list[str]): The cleaned lines of the source .sv file, as
            returned by read_file.
        **kwargs: Options controlling the output.
            filename (str): Name of the source file. The default output
                file is "tb_" + filename.
            output_file (str, optional): Custom output name (without
                extension). ".sv" is added automatically and overrides the
                default name.
            log (bool, optional): If True, prints all options and the file
                data to the console.
            tb_add (bool, optional): If True, appends "_tb" to each port
                name and connects the DUT ports by name instead of using
                ".*".
            time (str, optional): Timescale unit written in a `timescale
                line at the top of the file.
            precision (str, optional): Timescale precision, used with time.
            testcases (bool, optional): If True, adds num_tests and
                num_passed variables, initializes them, and adds a final
                $display and $finish().

    Returns:
        None. The testbench is appended to the output file.

    Notes:
        write_file opens in append mode, so running this on an existing
        output file adds to it rather than replacing it.
    """
    # End of Claude code
    output_file = "tb_" + kwargs.get('filename')
    test_bench_add = ""

    if kwargs.get('log'):
        for key, value in kwargs.items():
            print(f"The choice is {key}, the value is {value}")
        print(f"\n\nThis file data is that has been read is: {filedata}")
        
    if kwargs.get('tb_add'):
        test_bench_add = "_tb"
        
    if (kwargs.get('output_file')):
        output_file = kwargs.get('output_file') + '.sv'

    #adds the time variable if selected and puts it in the top of the program
    if kwargs.get('time'):
        write_file(output_file, f"`timescale {kwargs.get('time')} / {kwargs.get('precision')}\n")

    write_file(output_file, f"module {output_file.replace(".sv","")}();\n")

    commands = []

    #gets all the input and output of the verilog code for future use
    for value in filedata:
        spot_one = value.find("input")
        spot_two = value.find("output")

        if spot_one != -1 or spot_two != -1:

            #make sure that it pulls the right word and the whole word
            start = value.find("logic")
            ends = []

            comma_end = value.find(",", start)
            len_end = len(value)
            
            if comma_end != -1:
                ends.append(comma_end)
            if len_end != -1:
                ends.append(len_end)
                
            commands.append(value[start:min(ends)])

    #goes through the commands and adds testbench to there name if the flag was set above. 
    for value in commands:
        name = value + test_bench_add + ";\n"
        write_file(output_file, "\t" + name)

    write_file(output_file, "\n")

    #adds part of the test cases varibles 
    if kwargs.get('testcases'):
        write_file(output_file, "\tint num_tests;\n")
        write_file(output_file, "\tint num_passed;\n\n")

    #writes different things based on if the tb add was selected as a flag or not.
    if kwargs.get('tb_add'):
        write_file(output_file, output_file.replace("tb_","").replace(".sv","") + " DUT(\n")
        for i in range(len(commands) - 1):
            idx = findSpace(commands[i])
            to_write = ("." + (commands[i])[idx + 1:] + f'({(commands[i])[idx + 1:] + test_bench_add}),\n')
            
            write_file(output_file, to_write)
            
        idx = findSpace(commands[len(commands) - 1])
        to_write = "." + (commands[len(commands) - 1])[idx + 1:] + f'({(commands[len(commands) - 1])[idx + 1:] + test_bench_add})\n'
        
        write_file(output_file, to_write)
        write_file(output_file, ");\n\n")
        
    else:
        write_file(output_file, output_file.replace("tb_","").replace(".sv","") + " DUT(.*);\n\n")

    write_file(output_file,"\n\n\tinitial begin\n")
    write_file(output_file, '\t\t$dumpfile("waveform.fst");\n')

    #adds the stuff needed at the end if test cases being added was selected
    
    if(kwargs.get('testcases')):
        write_file(output_file, '\t\t$dumpvars;\n\n')
        write_file(output_file, '\t\tnum_tests = 0;\n')
        write_file(output_file, '\t\tnum_passed = 0;\n\n\n\n')
        write_file(output_file, '\t\t$display("Passed %0d/%0d tests.", num_passed, num_tests);\n')
        write_file(output_file, '\t\t$finish();\n')
        
    else:
        write_file(output_file, '\t\t$dumpvars;\n\n\n\n')

    #writes the closing lines for the output program.
    write_file(output_file, '\tend\n')
    write_file(output_file, 'endmodule')
    