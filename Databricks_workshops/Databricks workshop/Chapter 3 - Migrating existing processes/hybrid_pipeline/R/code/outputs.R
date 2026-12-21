################################################################################
# This script saves pipeline outputs into the outputs folder
################################################################################

# Create summary of average pupil premium percentage by Ofsted rating ----

avg_pupil_premium_by_ofsted <- pupils_schools_aut %>%
  group_by(ofsted_rating) %>%
  summarise(
    pupils = n(),
    avg_pupil_premium_pct = mean(pupil_premium_pct, na.rm = TRUE),
    median_pupil_premium_pct = median(pupil_premium_pct, na.rm = TRUE),
    .groups = "drop"
  ) %>%
  arrange(desc(pupils)) %>%
  filter(!is.na(ofsted_rating))

write.csv(
  avg_pupil_premium_by_ofsted,
  file = "Databricks_workshops/Databricks workshop/Chapter 3 - Migrating existing processes/hybrid_pipeline/outputs/avg_pupil_premium_by_ofsted.csv",
  row.names = FALSE
)
