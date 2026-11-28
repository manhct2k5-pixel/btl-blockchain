/*==============================================================================
  run_all.do — Replication package master script

  Paper:   "Vote Delegation and Conformity in DAO Governance"
  Journal: Communications of the Association for Information Systems (CAIS)
  Author:  Ali Ahmed, Louisiana State University

  Runs the full pipeline: raw CSV files -> analysis dataset -> Tables 1-7.

  BEFORE RUNNING: set Stata's working directory to the folder where this
  package was unzipped, then run this file:
      cd "<path to the package folder>"
      do "run_all.do"
  All paths in the package are relative to that folder; nothing needs editing.
==============================================================================*/

version 18
clear all
set more off

capture confirm file "data/raw/votes.csv"
if _rc {
    di as error "Cannot find data/raw/votes.csv."
    di as error "Set the working directory to the replication package folder first:"
    di as error `"    cd "<path to the package folder>""'
    exit 601
}

// required user-written packages (install with: ssc install <name>)
which reghdfe
which ftools
which esttab
which outreg2
which asdoc

capture mkdir "data/processed"
capture mkdir "output"
capture mkdir "output/tables"

capture log close
log using "output/run_all.log", replace text

do "code/01_import.do"
do "code/02_build_dataset.do"
do "code/03_tables.do"

log close
di "Replication complete. Tables are in output/tables/."
