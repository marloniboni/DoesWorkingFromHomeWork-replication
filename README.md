# Working from home at Ctrip

For Problem Set 3, we reproduced Table II, column 1 and Figure VI. We also looked at how many people quit in each group and ran the main regression again using only the first 12 weeks of the experiment, along with all the pre-experiment weeks. [Bloom et al. (2015)](https://doi.org/10.1093/qje/qju032)

## Folder structure

```
main.R        runs the four R scripts in order
R/            the analysis scripts
Data/WFH/     the two data files from the authors' package
output/       created by figure6_calls.R
website/      Streamlit app for Problem Set 4
```

## How to run it

We used R 4.3.1 and the `haven` package. The code also runs with R 4.6.1 and haven 2.5.5.

Download the repository and unzip it. In RStudio, go to **File → New Project → Existing Directory** and choose the folder that contains `main.R` and the `Data` folder.

If you haven't installed `haven` yet, run this once in the Console.

```r
install.packages("haven")
```

To run everything, use

```r
source("main.R")
```

or run the scripts one at a time in this order.

```r
source("R/table2_col1.R")
source("R/figure6_calls.R")
source("R/attrition_check.R")
source("R/early_window_check.R")
```

- `table2_col1.R` prints the main regression result from Table II, column 1.
- `figure6_calls.R` plots the average number of calls per week for the home and office groups. The plot is saved as `output/figure6_calls.png`.
- `attrition_check.R` shows how many people quit in each group and compares the earlier performance of people who quit and people who stayed.
- `early_window_check.R` prints the full and shorter regression results side by side. It runs `table2_col1.R` again to get the full result.

## Data

The two data files we used are in `Data/WFH/`. The regressions and plot use `performance_during_exper.dta`. The check on who quit uses `quit_data.dta`. Both came from the [authors' replication package](https://drive.google.com/file/d/1xvEVI74v3xsfnwNvRwyOz9Mup-aNYiE8/view?usp=sharing).

## Website (Problem Set 4)

The interactive summary is online at <https://doesworkingfromhomework-replication-76nf5e2tex9wnhssgxznwx.streamlit.app/>. Its code is in `website/streamlit_app.py`.
