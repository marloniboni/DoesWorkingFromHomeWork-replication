# Check who quit in the groups originally assigned to home or office.
workers <- haven::read_dta(file.path("Data", "WFH", "quit_data.dta"))
workers$assignment <- factor(
  workers$expgroup, levels = c(0, 1), labels = c("Office", "Home")
)
workers$status <- factor(
  workers$quitjob, levels = c(0, 1), labels = c("Stayed", "Quit")
)

# Count how many quit in each group and turn that into a percentage.
counts <- with(workers, table(assignment, status))
print(counts)
print(round(100 * counts[, "Quit"] / rowSums(counts), 1))

# Were the people who later quit already performing differently at the start?
baseline <- with(workers, tapply(perform10, list(assignment, status), mean))
print(round(baseline, 3))
