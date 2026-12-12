# Reproduce Table II, column 1 from Bloom et al. (2015).
# Open the project folder in RStudio. If haven is missing, run:
# install.packages("haven")

data_path <- file.path("Data", "WFH", "performance_during_exper.dta")
if (!file.exists(data_path)) {
  stop("Open R in the Problem Set 3 folder so it can find ", data_path)
}
raw <- haven::read_dta(data_path)

# Keep the home and office groups and skip the transition week.
sample <- subset(raw, expgroup %in% c(0, 1) & year_week != 201049)
variables <- c("perform1", "experiment_treatment", "personid", "year_week")
sample <- sample[complete.cases(sample[variables]), variables]

fit_table2_col1 <- function(sample) {
  # Include worker and week fixed effects.
  model <- lm(
    perform1 ~ experiment_treatment + factor(personid) + factor(year_week),
    data = sample
  )

  # First take out the worker and week effects from the treatment variable.
  # We use what is left to calculate the standard error.
  adjusted_treatment <- residuals(lm(
    experiment_treatment ~ factor(personid) + factor(year_week),
    data = sample
  ))

  # Group the calculation by worker because weeks for the same person
  # can be related.
  worker_scores <- rowsum(adjusted_treatment * residuals(model), sample$personid)
  observations <- nobs(model)
  workers <- nrow(worker_scores)
  weeks <- length(unique(sample$year_week))
  parameters <- model$rank
  correction <- (workers / (workers - 1)) *
    ((observations - 1) / (observations - parameters))
  clustered_se <- sqrt(correction * sum(worker_scores^2)) /
    sum(adjusted_treatment^2)

  estimate <- unname(coef(model)["experiment_treatment"])
  margin <- qt(0.975, df = workers - 1) * clustered_se
  result <- data.frame(
    estimate = estimate,
    clustered_se = clustered_se,
    ci_lower = estimate - margin,
    ci_upper = estimate + margin,
    workers = workers,
    weeks = weeks,
    observations = observations
  )
  result
}

result <- fit_table2_col1(sample)
print(result, row.names = FALSE)
