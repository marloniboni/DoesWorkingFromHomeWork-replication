# Run the main regression first so we can compare it with the shorter version.
# Open the project folder and make sure haven is installed.
source(file.path("R", "table2_col1.R"))

# Keep all weeks before the experiment and the first 12 experiment weeks.
experiment_weeks <- sort(unique(sample$year_week[sample$experiment_treatment == 1]))
last_early_week <- experiment_weeks[12]
early_sample <- subset(sample, year_week <= last_early_week)
early_result <- fit_table2_col1(early_sample)

comparison <- rbind(
  data.frame(window = "Full experiment", result),
  data.frame(window = "First 12 experiment weeks", early_result)
)
cat("Last week included in the early window:", last_early_week, "\n")
print(comparison, row.names = FALSE, digits = 4)
