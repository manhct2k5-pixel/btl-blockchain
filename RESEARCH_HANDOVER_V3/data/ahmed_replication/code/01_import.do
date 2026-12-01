/*==============================================================================
  01_import.do — Import raw CSV files into Stata .dta format

  Input:  data/raw/votes.csv, data/raw/proposals.csv, data/raw/MANA-USD.csv
  Output: data/processed/votes.dta, proposals.dta, mana_valueusd.dta

  Paths are relative to the package root: run via run_all.do, or set the
  working directory to the package folder before running this file alone.
==============================================================================*/

version 18
clear all
set more off

**# Votes
import delimited "data/raw/votes.csv", clear
rename *, lower
save "data/processed/votes.dta", replace

**# Proposals
import delimited "data/raw/proposals.csv", clear
rename *, lower
save "data/processed/proposals.dta", replace

**# MANA-USD daily market price
import delimited "data/raw/MANA-USD.csv", clear
rename *, lower
gen votedate = date(date, "MDY")
format votedate %td
drop date
drop open high low adjclose
save "data/processed/mana_valueusd.dta", replace
