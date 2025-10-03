# Imports python modules
from time import time, sleep

# Imports print functions that check the lab
from print_functions_for_lab_checks import *

# Imports functions created for this program
from get_input_args import get_input_args
from get_pet_labels import get_pet_labels
from classify_images import classify_images
from adjust_results4_isadog import adjust_results4_isadog
from calculates_results_stats import calculates_results_stats
from print_results import print_results

# Main program function defined below
def main():
    start_time = time() #TESTED sleep(seconds) and it works
    
    in_arg = get_input_args() # parse input arguments dir,arch,dogfile


    
    results = get_pet_labels(in_arg.dir) # use text manipulation to parse labels for each filename



    classify_images(in_arg.dir, results, in_arg.arch) # 
  

    
    adjust_results4_isadog(results, in_arg.dogfile)



    results_stats = calculates_results_stats(results)



    print_results(results, results_stats, in_arg.arch, True, True)
    
    end_time = time()
    
    tot_time = end_time - start_time
    print("\n** Total Elapsed Runtime:",
          str(int((tot_time/3600)))+":"+str(int((tot_time%3600)/60))+":"
          +str(int((tot_time%3600)%60)) )
    

# Call to main function to run the program
if __name__ == "__main__":
    main()
