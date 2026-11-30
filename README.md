# Working from home at Ctrip

For Problem Set 3, we reproduced Table II, column 1 and Figure VI. We also looked at how many people quit in each group and ran the main regression again using only the first 12 weeks of the experiment, along with all the pre-experiment weeks. [Bloom et al. (2015)](https://doi.org/10.1093/qje/qju032)

## How to run it

Download the repository and unzip it. In RStudio, go to **File → New Project → Existing Directory** and choose the folder that contains the R scripts and the `Data` folder.

If you haven't installed `haven` yet, run this once in the Console.

```r
install.packages("haven")
```

Run the scripts one at a time in the Console.

```r
source("table2_col1.R")
source("figure6_calls.R")
source("attrition_check.R")
source("early_window_check.R")
```

- `table2_col1.R` prints the main regression result from Table II, column 1.
- `figure6_calls.R` plots the average number of calls per week for the home and office groups. The plot is saved as `output/figure6_calls.png`.
- `attrition_check.R` shows how many people quit in each group and compares the earlier performance of people who quit and people who stayed.
- `early_window_check.R` prints the full and shorter regression results side by side. It runs `table2_col1.R` again to get the full result.

## Data

The two data files we used are in `Data/WFH/`. The regressions and plot use `performance_during_exper.dta`. The check on who quit uses `quit_data.dta`. Both came from the [authors' replication package](https://drive.google.com/file/d/1xvEVI74v3xsfnwNvRwyOz9Mup-aNYiE8/view?usp=sharing).
