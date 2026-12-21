################################################################################
# This script runs the entire R/SQL hybrid pipeline

# All scripts sourced here are stored in the code folder
# All data read into the pipeline is stored in csv files in the data folder
# Outputs are saved as csv files in the outputs folder

################################################################################

## Install required packages if not already installed
if (!require(dplyr)) {
  install.packages("dplyr")
}
if (!require(magrittr)) {
  install.packages("magrittr")
}
if (!require(tidyr)) {
  install.packages("tidyr")
}
if (!require(stringr)) {
  install.packages("stringr")
}
if (!require(odbc)) {
  install.packages("odbc")
}

## Load required packages
library(dplyr)
library(magrittr)
library(tidyr)
library(stringr)
library(odbc)

## Read in the data files
source(
  "Databricks_workshops/Databricks workshop/Chapter 3 - Migrating existing processes/hybrid_pipeline/R/code/data_ingestion.R"
)

## Carry out required manipulation of input data
source(
  "Databricks_workshops/Databricks workshop/Chapter 3 - Migrating existing processes/hybrid_pipeline/R/code/data_manipulation.R"
)

## Save output files
source(
  "Databricks_workshops/Databricks workshop/Chapter 3 - Migrating existing processes/hybrid_pipeline/R/code/outputs.R"
)
