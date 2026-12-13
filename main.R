# Run every part of the Problem Set 3 analysis in order.
# Open the project folder (the one with this file and the Data folder) first.
# If haven is missing, run install.packages("haven") once.

source(file.path("R", "table2_col1.R"))        # Table II, column 1
source(file.path("R", "figure6_calls.R"))      # Figure VI, saved to output/figure6_calls.png
source(file.path("R", "attrition_check.R"))    # who quit in each group
source(file.path("R", "early_window_check.R")) # full experiment vs. first 12 weeks
