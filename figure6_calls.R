# Recreate Figure VI from Bloom et al. (2015).
# In the authors' files, this is Figure4.pdf.
# Run this from the project folder once haven is installed.

data_path <- file.path("Data", "WFH", "performance_during_exper.dta")
raw <- haven::read_dta(data_path)
workers <- subset(raw, expgroup %in% c(0, 1))

# Find the average calls for each group each week, leaving out missing counts.
# Use the earliest date from the home group for each week.
calls <- aggregate(phonecallraw ~ year_week + expgroup, workers, mean)
dates <- aggregate(date ~ year_week + expgroup, workers, min)
home_dates <- subset(dates, expgroup == 1, c(year_week, date))
weekly <- merge(calls, home_dates, by = "year_week")

# Use the same week numbers as the authors' Stata code.
year <- as.integer(format(weekly$date, "%Y"))
day_of_year <- as.integer(format(weekly$date, "%j"))
weekly$stata_week <- 52 * (year - 1960) + pmin((day_of_year - 1) %/% 7, 51)
weekly <- subset(weekly, stata_week != 2600)

office <- subset(weekly, expgroup == 0)
home <- subset(weekly, expgroup == 1)
output_dir <- "output"
dir.create(output_dir, showWarnings = FALSE)

png(file.path(output_dir, "figure6_calls.png"), width = 1200, height = 700, res = 140)
par(mar = c(5, 5, 3, 1))
plot(
  office$stata_week, office$phonecallraw, type = "l", lwd = 2,
  col = "#475569", xaxt = "n", xlim = range(weekly$stata_week),
  ylim = range(weekly$phonecallraw), xlab = "Week",
  ylab = "Average calls per worker", main = "Weekly phone calls by assignment group"
)
ticks <- seq(2600, 2680, by = 8)
axis(1, at = ticks, labels = paste0(ticks %/% 52 + 1960, "w", ticks %% 52 + 1))
lines(home$stata_week, home$phonecallraw, col = "#007C83", lwd = 2)
abline(v = 2647.5, lty = 2, col = "gray45")
legend(
  "bottomleft", c("Assigned to office", "Assigned to home", "Experiment begins"),
  col = c("#475569", "#007C83", "gray45"), lwd = c(2, 2, 1),
  lty = c(1, 1, 2), bty = "n"
)
invisible(dev.off())

cat("Saved output/figure6_calls.png\n")
